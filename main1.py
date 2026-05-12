from functools import reduce
from pprint import pprint

def main():
    # Варіант 7: Дата, Кроки, Калорії
    data = [
        {'date': '2023-10-01', 'steps': 12000, 'calories': 400},
        {'date': '2023-10-02', 'steps': 8000,  'calories': 250},
        {'date': '2023-10-03', 'steps': 15000, 'calories': 550},
        {'date': '2023-10-04', 'steps': 11000, 'calories': 380},
        {'date': '2023-10-05', 'steps': 9500,  'calories': 300}
    ]

    print("Початкові дані:")
    pprint(data)
    print()
    filtered_data = list(filter(lambda x: x['steps'] > 10000, data))
    
    print("Дні, коли пройдено більше 10 000 кроків:")
    pprint(filtered_data)

    mapped_data = list(map(lambda x: x['calories'] * 0.15, filtered_data))
    
    print("\nРозрахована маса спаленого жиру (г) для цих днів:")
    print(mapped_data)

    if mapped_data:
        total_fat_burned = reduce(lambda acc, x: acc + x, mapped_data)
    else:
        total_fat_burned = 0

    print()
    print(f"Загальна маса спаленого жиру за період: {total_fat_burned:.2f} г")

if __name__ == "__main__":
    main()