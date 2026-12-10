
import json
from pathlib import Path

examples = [
    {
        "page": 21,
        "section": "4.2 Logistic Regression",
        "type": "worked_example",
        "title": "Interpreting a credit model",
        "content": (
            "A logistic model for loan default gives the feature "
            "“number of late payments” a weight of 0.4. Raising a feature "
            "by one unit adds its weight to the log-odds, which multiplies "
            "the odds by about 1.5. So each additional late payment makes "
            "default roughly one and a half times as likely in odds terms, "
            "all else being equal. A weight of −0.7 on “years with current "
            "employer” would instead halve the odds for each additional year."
        )
    }
]

output_path = Path("extracted/worked_examples.json")

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(examples, file, ensure_ascii=False, indent=2)

print("Worked examples saved successfully!")
print("Total examples:", len(examples))
