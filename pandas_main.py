import pandas as pd

def main():
    """
    簡単なデータフレームを作成して表示する関数
    """
    data = {'Name': ['Alice', 'Bob', 'Charlie'],
            'Age': [25, 30, 35]}
    df = pd.DataFrame(data)
    print("作成したデータフレーム:")
    print(df)

if __name__ == "__main__":
    main()
	