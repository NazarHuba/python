import math

def sum_odd_positions(arr):
    """Обчислює суму елементів з непарними номерами (1, 3, 5...)"""
    # У Python непарні номери відповідають парним індексам: 0, 2, 4...
    return sum(arr[i] for i in range(0, len(arr), 2))

def sum_between_negatives(arr):
    """Обчислює суму між першим і останнім від’ємними елементами"""
    neg_indices = [i for i, x in enumerate(arr) if x < 0]
    
    if len(neg_indices) < 2:
        return 0  # Від'ємних елементів менше двох
    
    first_neg = neg_indices[0]
    last_neg = neg_indices[-1]
    
    # Сума елементів МІЖ ними (не включаючи самі ці елементи)
    return sum(arr[first_neg + 1 : last_neg])

def compress_array(arr):
    """Стискає масив, видаляючи елементи |x| <= 1"""
    # Відбираємо елементи, що залишаються
    new_arr = [x for x in arr if abs(x) > 1]
    # Кількість нулів, які треба додати в кінець
    zeros_count = len(arr) - len(new_arr)
    new_arr.extend([0.0] * zeros_count)
    return new_arr

def main():
    print("--- Програма обробки одновимірного масиву ---")
    
    # Введення даних
    try:
        input_data = input("Введіть елементи масиву через пробіл: ")
        array = [float(x) for x in input_data.split()]
    except ValueError:
        print("Помилка: введіть коректні дійсні числа.")
        return

    if not array:
        print("Масив порожній.")
        return

    # Виклик функцій та виведення результатів
    s_odd = sum_odd_positions(array)
    s_between = sum_between_negatives(array)
    compressed = compress_array(array)

    print(f"\n1. Сума елементів з непарними номерами: {s_odd}")
    print(f"2. Сума елементів між першим і останнім від'ємними: {s_between}")
    print(f"3. Стиснутий масив: {compressed}")

if __name__ == "__main__":
    main()
