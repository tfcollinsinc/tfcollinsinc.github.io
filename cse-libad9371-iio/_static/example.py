"""Generate a profile for the wizard's default settings with a 50 MHz Rx path,
check that it fits a system with the ADRV9371 reference design's JESD204 links,
and print it."""
import sys

import ad9371_pg

cfg = ad9371_pg.Config()                    # what the wizard's GUI starts with
cfg.rx.output_rate_MHz = 61.44
cfg.rx.RFBW_MHz = 50

try:
    profile = ad9371_pg.generate(cfg)
except ad9371_pg.ConfigError as e:
    sys.exit(f"rejected: {e}")              # the wizard's own message

target = ad9371_pg.Target()
target.name = "my-board"
for link, (M, L) in {ad9371_pg.Link.RX: (4, 2), ad9371_pg.Link.ORX: (2, 2), ad9371_pg.Link.TX: (4, 4)}.items():
    target.link[link].M, target.link[link].L = M, L
target.dev_clk_source_MHz = 1228.8          # AD9528: 1228.8 MHz divided by 1 to 256
target.dev_clk_max_div = 256

report = ad9371_pg.check_target(profile, target)
if not report.fits:
    sys.exit("\n".join(f"does not fit: {p}" for p in report.problems))

try:
    text = ad9371_pg.format_profile(profile)   # what profile_config takes
except ad9371_pg.FormatError as e:
    sys.exit(f"cannot be written: {e}")
sys.stdout.write(text)
