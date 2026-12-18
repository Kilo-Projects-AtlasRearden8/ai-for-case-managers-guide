"""CLI entry point for aimcp utilities."""

from aimcp import generate_note, summarize_records, meeting_prep


def main():
    import sys
    import argparse

    parser = argparse.ArgumentParser(description="Plain-English AI help for case managers")
    sub = parser.add_subparsers(dest="command")

    # generate-note
    p_gen = sub.add_parser("generate-note", help="Draft a client note from bullet-point input")
    p_gen.add_argument("input", help="Free-form client data string")
    p_gen.add_argument("--style", default="plain-english", help="Output style (default: plain-english)")

    # summarize-records
    p_sum = sub.add_parser("summarize-records", help="Summarize a client record file")
    p_sum.add_argument("file", help="Path to client record text file")
    p_sum.add_argument("--focus", default="progress", help="Focus area: progress, medications, needs, all (default: progress)")

    # meeting-prep
    p_meet = sub.add_parser("meeting-prep", help="Generate a meeting agenda")
    p_meet.add_argument("cases", nargs="+", help="List of case identifiers")
    p_meet.add_argument("topics", nargs="+", help="List of discussion topics")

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