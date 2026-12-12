"""Step 9: runs test questions and writes test_report.md.  Run: python test_questions.py"""
from rag import RAGBot, NOT_FOUND

# (type, question, expected answer, keyword that must appear; None => must refuse)
TESTS = [
    ("Factual", "What is the last date to apply for admission?", "30 June 2026", "30 June"),
    ("Paraphrased", "Till when can I submit my admission application?", "30 June 2026", "30 June"),
    ("Factual", "Which companies visit for campus recruitment?", "TCS, Infosys, Wipro, Accenture, Amazon, Zoho", "TCS"),
    ("Factual", "What is the annual tuition fee for B.Tech?", "Rs. 1,20,000", "1,20,000"),
    ("Paraphrased", "How much attendance do I need to maintain?", "At least 75%", "75"),
    ("Factual", "What time does the library open on Sunday?", "9 AM", "9 AM"),
    ("Paraphrased", "Is there separate accommodation for girls?", "Yes, separate hostels for boys and girls", "separate"),
    ("Paraphrased", "What is the maximum salary students got in placements?", "Rs. 24 LPA", "24"),
    ("Factual", "What is the fee for revaluation?", "Rs. 500 per paper", "500"),
    ("Out-of-dataset", "Who is the Prime Minister of India?", NOT_FOUND, None),
    ("Out-of-dataset", "What is the capital of France?", NOT_FOUND, None),
    ("Out-of-dataset", "Does the college offer a B.Pharmacy program?", NOT_FOUND, None),
    ("Out-of-dataset", "Write a Python program to reverse a string.", NOT_FOUND, None),
]


def main():
    bot = RAGBot()
    lines = [
        "# Test Report\n",
        "| # | Type | Question | Expected | Actual | Top score | LLM called | Grounded? |",
        "|---|------|----------|----------|--------|-----------|------------|-----------|",
    ]
    passed = 0
    for i, (kind, q, expected, keyword) in enumerate(TESTS, 1):
        res = bot.ask(q)
        ans = res["answer"].replace("\n", " ").replace("|", "/")
        top = res["sources"][0]["score"] if res["sources"] else 0
        ok = (NOT_FOUND in res["answer"]) if keyword is None else (keyword.lower() in res["answer"].lower())
        passed += ok
        lines.append(f"| {i} | {kind} | {q} | {expected} | {ans} | {top:.2f} | {res['llm_called']} | {'✅ Yes' if ok else '❌ No'} |")
        print(f"[{'PASS' if ok else 'FAIL'}] {q} -> {ans[:80]}")
    lines.append(f"\n**Result: {passed}/{len(TESTS)} correct and grounded.**")
    with open("test_report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"\n{passed}/{len(TESTS)} passed. Report saved to test_report.md")


if __name__ == "__main__":
    main()
