from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from langchain.prompts.chat import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
)
from tqdm import tqdm

from src.shared import get_response, setup_models

load_dotenv()

models = setup_models()

data = pd.read_csv("../../datasets/FlakeBench/FlakeBench_dataset.csv")

ids_to_remove = {7, 16, 51, 5638, 477, 285}

if "id" in data.columns:
    data = data[~data["id"].isin(ids_to_remove)]
else:
    data = data.drop(index=[i for i in ids_to_remove if i in data.index])

print(len(data), ": Length of the data")

human_template = """{text}"""
human_message_prompt = HumanMessagePromptTemplate.from_template(human_template)

PROMPTS_DIR = Path("./prompts")

file_prompts = {}
prompt_names = ("few-shot-cot",)
for name in prompt_names:
    p = PROMPTS_DIR / f"{name}.md"
    with p.open("r", encoding="utf-8") as f:
        file_prompts[name] = f.read()

prompts = file_prompts


def run_experiment(rep_index: int):
    for prompt_name, system_role in prompts.items():
        results = pd.DataFrame()
        system_message_prompt = SystemMessagePromptTemplate.from_template(
            system_role, template_format="jinja2"
        )
        chat_prompt = ChatPromptTemplate.from_messages(
            [system_message_prompt, human_message_prompt]
        )
        chain = chat_prompt | models[0]["model"]

        rows = []
        for index, row in tqdm(
            data.iterrows(), total=len(data), desc=f"rep={rep_index} {prompt_name}"
        ):
            code = row["full_code"]
            label_text = str(row["label"]).strip().lower()
            label = 0 if label_text == "non-flaky" else 1
            test_name = f"{row['project']}::{row['test_name']}"
            human_prompt = f"""
            <CODE>
            {code}
            </CODE>
            """
            try:
                response = get_response(chain, human_prompt)
                rows.append(
                    {
                        "response": response.content,
                        "label": label_text,
                        "flaky_label": label,
                        "test_name": test_name,
                    }
                )
            except Exception as e:
                print("Error:", e, "Index:", index)
                continue
        if rows:
            results = pd.DataFrame(rows)
            out = f"./results/flakebench-binary-result-{prompt_name}_{rep_index}.csv"
            results.to_csv(out, index=False)
            print("Saved:", out)


for i in range(3):
    run_experiment(i)
