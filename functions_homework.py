import csv


INPUT_DATA = "Corp_Summary.csv"
OUTPUT_DATA = "Summary_Result.csv"


def read_rows(
    path: str = INPUT_DATA,
    delim: str = ";",
) -> list[dict[str, str]]:
    """
    Read input CSV in UTF-8 for correct opening.
    Return rows as a list of dicts.
    """
    rows: list[dict[str, str]] = []
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=delim)
        for row in reader:
            rows.append(row)
    return rows


def build_hierarchy(rows: list[dict[str, str]]) -> dict[str, list[str]]:
    """
    Build a hierarchy of departments and their teams.
    """
    data: dict[str, set[str]] = {}
    for r in rows:
        dept = r["Департамент"]
        team = r["Отдел"]
        if dept not in data:
            data[dept] = set()
        data[dept].add(team)
    result: dict[str, list[str]] = {}
    for dept, teams in data.items():
        result[dept] = sorted(teams)
    return result


def compute_department_summary(
    rows: list[dict[str, str]],
) -> list[tuple[str, int, int, int, int]]:
    """
    Calculate summary per department:
    headcount, min, max, and average salary.
    """
    salaries: dict[str, list[int]] = {}
    for r in rows:
        dept = r["Департамент"]
        s = r["Оклад"].strip()
        sal = int(s)
        if dept not in salaries:
            salaries[dept] = []
        salaries[dept].append(sal)
    output: list[tuple[str, int, int, int, int]] = []
    for dept, nums in salaries.items():
        mn = min(nums)
        mx = max(nums)
        avg = int(round(sum(nums) / len(nums)))
        output.append((dept, len(nums), mn, mx, avg))
    output.sort()
    return output


def print_hierarchy(h: dict[str, list[str]]) -> None:
    """
    Print the hierarchy of departments and their teams.
    """
    print("Иерархия команд:")
    for dept in sorted(h):
        print(f" - {dept}:")
        for team in h[dept]:
            print(f"    * {team}")


def print_summary(summary: list[tuple[str, int, int, int, int]]) -> None:
    """
    Print summary by departments.
    """
    print("Сводный отчет по департаментам:")
    print("Департамент || Численность || Вилка || Средняя зарплата")
    for dept, cnt, mn, mx, avg in summary:
        print(f"{dept} || {cnt} || {mn}–{mx} || {avg}")


def save_summary_to_csv(
    summary: list[tuple[str, int, int, int, int]],
    path: str = OUTPUT_DATA,
    delim: str = ";",
) -> None:
    """
    Save summary to CSV with delimiter ';' as in the input file.
    """
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=delim)
        w.writerow(
            [
                "Департамент",
                "Численность",
                "Мин оклад",
                "Макс оклад",
                "Средняя зп",
            ]
        )
        for row in summary:
            w.writerow(row)


def menu() -> None:
    """
    Меню:
      1 — показать иерархию,
      2 — показать сводку,
      3 — сохранить сводку в CSV.
    """
    rows = read_rows()
    while True:
        print("\n1 — Иерархия\n2 — Сводка\n3 — Сохранить CSV")
        case = input("Выберите: ").strip()
        if case == "1":
            print_hierarchy(build_hierarchy(rows))
        elif case == "2":
            print_summary(compute_department_summary(rows))
        elif case == "3":
            save_summary_to_csv(compute_department_summary(rows))
            print(f"Сохранено в {OUTPUT_DATA}")


if __name__ == "__main__":
    menu()
