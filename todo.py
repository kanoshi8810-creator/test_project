# ========================================
# シンプル ToDo リスト
# ========================================
# 使い方:
#   python todo.py


def show_menu():
    """メニューを表示する"""
    print("\n" + "=" * 35)
    print("       ToDo リスト メニュー")
    print("=" * 35)
    print("  1: タスクを追加する")
    print("  2: タスクの一覧を見る")
    print("  3: タスクを削除する")
    print("  0: 終了")
    print("=" * 35)


def add_task(tasks):
    """タスクを追加する関数
    tasks: タスクが入ったリスト（追加先）
    """
    name = input("追加するタスク名を入力してください → ").strip()

    # 何も入力されなかった場合はスキップ
    if not name:
        print("タスク名が空です。入力してください。")
        return

    # タスクを辞書形式で追加する
    # 辞書を使うと「名前」と「完了フラグ」をまとめて管理できる
    tasks.append({"name": name, "done": False})
    print(f'✅ タスク「{name}」を追加しました。')


def show_tasks(tasks):
    """タスクの一覧を表示する関数"""

    # タスクが1件もない場合
    if not tasks:
        print("\nタスクはまだありません。")
        return

    print("\n--- タスク一覧 ---")
    # enumerate() を使うと、番号（0始まり）と中身を同時に取り出せる
    for i, task in enumerate(tasks):
        # 完了済みなら "[完了]"、未完了なら "[  ]" を表示
        status = "[完了]" if task["done"] else "[  ]"
        print(f"  {i + 1}. {status} {task['name']}")
    print("------------------")


def delete_task(tasks):
    """タスクを削除する関数"""

    # まず一覧を表示して、どのタスクか選んでもらう
    show_tasks(tasks)

    if not tasks:
        return  # タスクがなければ何もしない

    user_input = input("削除するタスクの番号を入力してください → ").strip()

    # 数字以外が入力されたときのチェック
    if not user_input.isdigit():
        print("数字を入力してください。")
        return

    number = int(user_input)

    # 番号が範囲外でないかチェック（1〜タスク数まで有効）
    if number < 1 or number > len(tasks):
        print(f"1 〜 {len(tasks)} の番号を入力してください。")
        return

    # リストのインデックスは 0 始まりなので -1 する
    removed = tasks.pop(number - 1)
    print(f'🗑️  タスク「{removed["name"]}」を削除しました。')


def main():
    """プログラム全体の流れを管理するメイン関数"""

    # タスクを保存するリスト（プログラムが終わると消える）
    tasks = []

    print("ToDoリストへようこそ！")

    while True:
        show_menu()
        user_input = input("番号を入力してください → ").strip()

        if user_input == "1":
            add_task(tasks)
        elif user_input == "2":
            show_tasks(tasks)
        elif user_input == "3":
            delete_task(tasks)
        elif user_input == "0":
            print("\nToDoリストを終了します。またね！👋")
            break  # whileループを抜けてプログラム終了
        else:
            print("0〜3 の番号を入力してください。")


# このファイルを直接実行したときだけ main() を呼ぶ
if __name__ == "__main__":
    main()
