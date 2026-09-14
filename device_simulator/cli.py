"""CLI entrypoint: python -m device_simulator.cli"""
import argparse


def main(argv=None):
    parser = argparse.ArgumentParser(prog="device-simulator")
    parser.add_argument("--fleet", default="demo-fleet")
    parser.add_argument("--count", type=int, default=10)
    parser.add_argument("--minutes", type=float, default=5.0)
    parser.add_argument("--models", nargs="+", default=["hlx-thermo-200"])
    args = parser.parse_args(argv)
    print(f"simulating fleet={args.fleet} count={args.count} for {args.minutes}min")
    # build devices per model and run the FleetRuntime
    raise SystemExit("runtime wiring pending (see HEL-402)")


if __name__ == "__main__":
    main()
