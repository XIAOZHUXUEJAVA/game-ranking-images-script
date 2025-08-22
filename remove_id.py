import re

def remove_duplicate_ids(input_file: str, output_file: str):
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    # 匹配 { id: "...", ... } 这样的对象
    # 用非贪婪 .*? 匹配每个对象的内容
    pattern = re.compile(r"\{[^}]*id:\s*\"([^\"]+)\"[^}]*\}", re.DOTALL)

    seen_ids = set()
    unique_objects = []

    for match in pattern.finditer(content):
        obj_text = match.group(0)   # 整个对象 {...}
        game_id = match.group(1)    # id 值

        if game_id not in seen_ids:
            seen_ids.add(game_id)
            unique_objects.append(obj_text)

    # 拼回 ts 文件格式
    output = "import { Game } from \"./types\";\n\n"
    output += "export const GAME_LIBRARY: Game[] = [\n"
    output += ",\n".join(unique_objects)
    output += "\n];\n"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"去重完成，结果已写入 {output_file}")


if __name__ == "__main__":
    remove_duplicate_ids("games.ts", "games_dedup.ts")
