"""Optional CPU smoke test. Requires GNU Arm Embedded toolchain and unicorn."""
import subprocess
import tempfile
from pathlib import Path
from unicorn import Uc, UC_ARCH_ARM, UC_MODE_THUMB
from unicorn.arm_const import UC_ARM_REG_SP, UC_ARM_REG_LR, UC_ARM_REG_R0, UC_ARM_REG_PC

source = """
#include "contract.h"
#include "example.h"
int test(unsigned seed) {
    struct AtlasConditions q = {seed, 7, 9, 128, 0, SKY_DEFER};
    struct AtlasObservation site = {seed, SKY_CLEAR, 1};
    return Exercise(site) || Contract() ? -1 : AtlasWeather_Query(q);
}
"""
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    subprocess.run(["arm-none-eabi-gcc", "-mcpu=arm7tdmi", "-mthumb", "-Os",
                    "-DATLAS_WORLD=1", "-DATLAS_CREATURE=1", "-DATLAS_LIFE=1", "-DATLAS_REGION=1",
                    "-ffreestanding", "-nostdlib", "-I", Path(__file__).resolve().parent,
                    "-Wl,-Ttext=0x10000,-Tdata=0x14000,-e,test", "-x", "c", "-", "-o", "test.elf", "-lgcc"],
                   input=source, text=True, cwd=out, check=True)
    subprocess.run(["arm-none-eabi-objcopy", "-O", "binary", "test.elf", "test.bin"],
                   cwd=out, check=True)
    symbols = subprocess.check_output(["arm-none-eabi-nm", "test.elf"], cwd=out, text=True)
    entry = next(int(line.split()[0], 16) for line in symbols.splitlines() if line.endswith(" T test"))
    code = (out / "test.bin").read_bytes()
    cpu = Uc(UC_ARCH_ARM, UC_MODE_THUMB)
    cpu.mem_map(0x10000, 0x10000)
    cpu.mem_write(0x10000, code)
    results = set()
    for seed in range(64):
        cpu.reg_write(UC_ARM_REG_SP, 0x20000)
        cpu.reg_write(UC_ARM_REG_LR, 0x18001)
        cpu.reg_write(UC_ARM_REG_R0, seed)
        cpu.emu_start(entry | 1, 0x18000, count=100000)
        if cpu.reg_read(UC_ARM_REG_PC) != 0x18000:
            raise SystemExit("did not return")
        results.add(cpu.reg_read(UC_ARM_REG_R0))
    if results != {1, 2}:
        raise SystemExit(results)
    print("Thumb contract passed, binary bytes", len(code))
