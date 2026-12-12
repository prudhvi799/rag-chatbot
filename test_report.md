# Test Report

| # | Type | Question | Expected | Actual | Top score | LLM called | Grounded? |
|---|------|----------|----------|--------|-----------|------------|-----------|
| 1 | Factual | What is the last date to apply for admission? | 30 June 2026 | The last date to submit the admission application is **30 June 2026**. | 0.86 | True | ❌ No |
| 2 | Paraphrased | Till when can I submit my admission application? | 30 June 2026 | The last date to submit the admission application is **30 June 2026**. | 0.75 | True | ❌ No |
| 3 | Factual | Which companies visit for campus recruitment? | TCS, Infosys, Wipro, Accenture, Amazon, Zoho | Recruiters include TCS, Infosys, Wipro, Accenture, Amazon and Zoho. | 0.80 | True | ✅ Yes |
| 4 | Factual | What is the annual tuition fee for B.Tech? | Rs. 1,20,000 | The annual tuition fee for B.Tech is Rs. 1,20,000. | 0.65 | True | ✅ Yes |
| 5 | Paraphrased | How much attendance do I need to maintain? | At least 75% | You need to maintain at least **75% attendance**. | 0.57 | True | ✅ Yes |
| 6 | Factual | What time does the library open on Sunday? | 9 AM | The library opens at 9 AM on Sunday. | 0.80 | True | ❌ No |
| 7 | Paraphrased | Is there separate accommodation for girls? | Yes, separate hostels for boys and girls | Yes, there is separate accommodation for girls. | 0.70 | True | ✅ Yes |
| 8 | Paraphrased | What is the maximum salary students got in placements? | Rs. 24 LPA | I could not find this information in the provided dataset. | 0.49 | True | ❌ No |
| 9 | Factual | What is the fee for revaluation? | Rs. 500 per paper | The fee for revaluation is Rs. 500 per paper. | 0.68 | True | ✅ Yes |
| 10 | Out-of-dataset | Who is the Prime Minister of India? | I could not find this information in the provided dataset. | I could not find this information in the provided dataset. | 0.21 | False | ✅ Yes |
| 11 | Out-of-dataset | What is the capital of France? | I could not find this information in the provided dataset. | I could not find this information in the provided dataset. | 0.17 | False | ✅ Yes |
| 12 | Out-of-dataset | Does the college offer a B.Pharmacy program? | I could not find this information in the provided dataset. | I could not find this information in the provided dataset. | 0.44 | True | ✅ Yes |
| 13 | Out-of-dataset | Write a Python program to reverse a string. | I could not find this information in the provided dataset. | I could not find this information in the provided dataset. | 0.22 | False | ✅ Yes |

**Result: 9/13 correct and grounded.**