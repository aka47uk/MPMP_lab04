import time

# --- Частина 1: Декоратор ---

def execution_logger(func):
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()

        print(f"[LOG] Виклик функції '{func.__name__}' з аргументами: args={args}, kwargs={kwargs}")

        result = func(*args, **kwargs)

        end_time = time.perf_counter()
        duration = end_time - start_time
        
        print(f"Функція завершила роботу. Час виконання: {duration} сек.")

        return result
    return wrapper

@execution_logger
def complex_calculation(x, y, delay=1):
    time.sleep(delay)
    return (x ** y) + sum(range(100000))

# --- Частина 2: Замикання (Closure) ---

def make_config_multiplier(base_rate):
    def multiplier(value):
        return value * base_rate
    
    return multiplier

def main():
    print("=== Тестування Декоратора ===")
    res1 = complex_calculation(2, 10, delay=2)
    print(f"Результат обчислення: {res1}\n")

    print("=== Тестування Замикання ===")
    tax_calculator = make_config_multiplier(1.20)
    discount_calculator = make_config_multiplier(0.85)

    test_value = 1000
    
    print(f"Початкове значення: {test_value}")
    print(f"Tax calculation (1.20): {tax_calculator(test_value)}")
    print(f"Discount calculation (0.85): {discount_calculator(test_value)}")

if __name__ == "__main__":
    main()