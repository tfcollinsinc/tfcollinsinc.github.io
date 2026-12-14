usage: ad9371_pg_cli --config config.json --out profile.txt
                     [--format driver|matlab] [--stf|--no-stf] [--target target.json]
  --config  JSON configuration (examples in c/tests/cases)
  --out     output profile text file
  --format  driver (default): the file the Linux ad9371 driver loads through its
            profile_config attribute
            matlab: the file the MATLAB filter wizard writes, byte for byte (the
            Linux driver does not load it)
  --stf     also write the ADC response files <name>_rxadc.txt, <name>_orxadc.txt
            and, with the sniffer enabled, <name>_snfadc.txt next to the profile
            (default for --format matlab; --no-stf turns them off)
  --target  JSON description of the system the profile is for: the JESD204 links of
            its FPGA design, the device clocks it can supply (see targets/ and
            scripts/read-target.sh). The profile is only written when it fits;
            otherwise the reasons are printed and the exit status is 3
exit status: 0 written, 1 configuration rejected, 2 usage or I/O error,
             3 does not fit the target, 4 the profile cannot be expressed in the
             requested format
