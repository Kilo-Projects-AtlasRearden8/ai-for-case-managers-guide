"""CLI entry point for aimcp utilities."""

from aimcp import generate_note, summarize_records, meeting_prep


def main():
    import sys
    import argparse

    parser = argparse.ArgumentParser(description="Plain-English AI help for case managers", add_help=False)
    sub = parser.add_subparsers(dest="command", metavar="<command>")

    # generate-note
    p_gen = sub.add_parser("generate-note", help="Draft a client note from bullet-point input", add_help=False)
    p_gen.add_argument("input", help="Free-form client data string (use quotes)")
    p_gen.add_argument("--style", default="plain-english", help="Output style (default: plain-english)")

    # summarize-records
    p_sum = sub.add_parser("summarize-records", help="Summarize a client record file", add_help=False)
    p_sum.add_argument("file", help="Path to client record text file")
    p_sum.add_argument("--focus", default="progress", help="Focus area: progress, medications, needs, all (default: progress)")

    # meeting-prep
    p_meet = sub.add_parser("meeting-prep", help="Generate a meeting agenda", add_help=False)
    p_meet.add_argument("cases", nargs="+", help="List of case identifiers")
    p_meet.add_argument("--topics", nargs="+", default=["care-plan", "referrals"], help="Discussion topics (default: care-plan referrals)")

    # Handle help manually to show subcommand help
    if len(sys.argv) <= 1 or sys.argv[1] in ("-h", "--help"):
        parser.print_help()
        print("\nCommands:")
        print("  generate-note     Draft a client note from bullet points")
        print("  summarize-records Summarize a client record by topic")
        print("  meeting-prep      Generate a meeting agenda")
        print("\nRun 'python -m aimcp <command> --help' for command-specific help.")
        return

    args = parser.parse_args()

    if args.command == "generate-note":
        note = generate_note(args.input, args.style)
        print(note)
    elif args.command == "summarize-records":
        summary = summarize_records(args.file, args.focus)
        print(summary)
    elif args.command == "meeting-prep":
        agenda = meeting_prep(args.cases, args.topics)
        print(agenda)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()