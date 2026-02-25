import pandas as pd

def monday_to_dataframe(board_json):
    items = board_json["data"]["boards"][0]["items_page"]["items"]
    
    rows = []

    for item in items:
        row = {"Item Name": item["name"]}
        for col in item["column_values"]:
            row[col["id"]] = col["text"]
        rows.append(row)

    df = pd.DataFrame(rows)
    return df