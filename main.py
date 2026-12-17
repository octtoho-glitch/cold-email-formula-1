import os

# The 3-1-1 formula: 3 subjects, 1 observed problem, 1 low-friction ask; placeholders plus one filled example.
TEXT = (
    "THE 3-1-1 COLD EMAIL (any product; fill 4 blanks, send in 2 minutes)\n"
    "Subjects: 1) [FirstName], quick idea for [Company] 2) [PainPoint] at [Company]? 3) 15 min to cut [Metric]?\n"
    "Body: Hi [FirstName] — saw [Observation: their post, hire, launch]. "
    "Teams like [Company] lose [Cost: hrs/$] to [PainPoint]. "
    "[Product] fixes it by [OneMechanism] — [Proof: customer + number]. "
    "Worth 15 minutes Thursday, or shall I send the 2-minute demo? — [Name]\n"
    "Example: 'Hi Ana — saw Northwind hired 3 support reps in May. Teams your size lose ~6 hrs/week re-typing ticket notes. NoteFast drafts them from the call; Acme cut wrap-up 41%. Worth 15 min Thursday, or the 2-minute demo?'\n"
    "Follow-up (day 3): Floating this up, [FirstName] — if [PainPoint] isn't a priority, reply 'later' and I'll close the loop.\n"
    "Self-test: observation only true of them? one number? one-word reply possible? Fail = rewrite that line."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
