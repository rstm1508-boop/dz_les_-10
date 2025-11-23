def linear_search(numbers, target):
    """
    Линейный поиск числа в списке
    Возвращает индекс первого вхождения или -1 если не найдено
    """
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1


def binary_search(numbers, target):
    """
    Бинарный поиск числа в ОТСОРТИРОВАННОМ списке
    Возвращает индекс элемента или -1 если не найдено
    """
    left = 0
    right = len(numbers) - 1

    while left <= right:
        mid = (left + right) // 2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def bubble_sort(numbers):
    """
    Сортировка списка пузырьком
    Возвращает отсортированный список
    """
    n = len(numbers)
    # Создаем копию списка чтобы не изменять оригинал
    sorted_numbers = numbers.copy()

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if sorted_numbers[j] > sorted_numbers[j + 1]:
                # Меняем элементы местами
                sorted_numbers[j], sorted_numbers[j + 1] = sorted_numbers[j + 1], sorted_numbers[j]
                swapped = True
        # Если не было обменов, список уже отсортирован
        if not swapped:
            break
    return sorted_numbers


def get_min(numbers):
    """
    Находит минимальное значение в списке
    """
    if not numbers:
        return None

    min_value = numbers[0]
    for num in numbers:
        if num < min_value:
            min_value = num
    return min_value


def get_max(numbers):
    """
    Находит максимальное значение в списке
    """
    if not numbers:
        return None

    max_value = numbers[0]
    for num in numbers:
        if num > max_value:
            max_value = num
    return max_value


def get_avg(numbers):
    """
    Вычисляет среднее арифметическое списка
    """
    if not numbers:
        return None

    total = 0
    count = 0
    for num in numbers:
        total += num
        count += 1
    return total / count


def get_median(numbers):
    """
    Вычисляет медиану списка
    """
    if not numbers:
        return None

    # Создаем отсортированную копию
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)

    # Если количество элементов нечетное
    if n % 2 == 1:
        return sorted_numbers[n // 2]
    # Если количество элементов четное
    else:
        mid1 = sorted_numbers[n // 2 - 1]
        mid2 = sorted_numbers[n // 2]
        return (mid1 + mid2) / 2


def get_numbers_from_user():
    """
    Получает список чисел от пользователя
    """
    while True:
        try:
            numbers_input = input("Введите список чисел через пробел: ")
            numbers = list(map(int, numbers_input.split()))
            if not numbers:
                print("Список не может быть пустым!")
                continue
            return numbers
        except ValueError:
            print("Ошибка! Введите только числа, разделенные пробелами.")


def display_menu():
    """
    Отображает меню программы
    """
    print("\n" + "=" * 50)
    print("           МЕНЮ ПРОГРАММЫ")
    print("=" * 50)
    print("1. Найти число (линейный поиск)")
    print("2. Найти число (бинарный поиск)")
    print("3. Отсортировать список пузырьком")
    print("4. Найти минимальное значение")
    print("5. Найти максимальное значение")
    print("6. Найти среднее арифметическое")
    print("7. Найти медиану")
    print("8. Показать всю статистику")
    print("9. Выйти")
    print("=" * 50)


def display_statistics(numbers):
    """
    Отображает всю статистику по списку
    """
    print("\n" + "📊 СТАТИСТИКА СПИСКА")
    print("-" * 30)
    print(f"Список: {numbers}")
    print(f"Минимальное значение: {get_min(numbers)}")
    print(f"Максимальное значение: {get_max(numbers)}")
    print(f"Среднее арифметическое: {get_avg(numbers):.2f}")
    print(f"Медиана: {get_median(numbers)}")
    print(f"Отсортированный список: {sorted(numbers)}")


def main():
    """
    Основная функция программы
    """
    print("Добро пожаловать в программу работы со списками!")

    # Получаем список чисел от пользователя
    numbers = get_numbers_from_user()
    print(f"\nВаш список: {numbers}")

    while True:
        display_menu()

        choice = input("Выберите опцию (1-9): ").strip()

        if choice == '1':
            # Линейный поиск
            try:
                target = int(input("Введите число для поиска: "))
                index = linear_search(numbers, target)
                if index != -1:
                    print(f"✅ Число {target} найдено на позиции {index}")
                else:
                    print(f"❌ Число {target} не найдено в списке")
            except ValueError:
                print("❌ Ошибка! Введите целое число.")

        elif choice == '2':
            # Бинарный поиск
            try:
                target = int(input("Введите число для поиска: "))

                # Проверяем, отсортирован ли список
                is_sorted = numbers == sorted(numbers)
                if not is_sorted:
                    print("⚠️  Внимание: список не отсортирован!")
                    print("Для бинарного поиска список должен быть отсортирован.")
                    sort_choice = input("Хотите отсортировать список? (y/n): ").lower()
                    if sort_choice == 'y':
                        numbers = bubble_sort(numbers)
                        print(f"✅ Список отсортирован: {numbers}")
                    else:
                        print("❌ Бинарный поиск невозможен на неотсортированном списке")
                        continue

                index = binary_search(numbers, target)
                if index != -1:
                    print(f"✅ Число {target} найдено на позиции {index}")
                else:
                    print(f"❌ Число {target} не найдено в списке")

            except ValueError:
                print("❌ Ошибка! Введите целое число.")

        elif choice == '3':
            # Сортировка пузырьком
            print(f"Исходный список: {numbers}")
            numbers = bubble_sort(numbers)
            print(f"✅ Отсортированный список: {numbers}")

        elif choice == '4':
            # Минимальное значение
            min_val = get_min(numbers)
            print(f"📉 Минимальное значение в списке: {min_val}")

        elif choice == '5':
            # Максимальное значение
            max_val = get_max(numbers)
            print(f"📈 Максимальное значение в списке: {max_val}")

        elif choice == '6':
            # Среднее арифметическое
            avg_val = get_avg(numbers)
            print(f"📊 Среднее арифметическое: {avg_val:.2f}")

        elif choice == '7':
            # Медиана
            median_val = get_median(numbers)
            print(f"🎯 Медиана списка: {median_val}")

        elif choice == '8':
            # Вся статистика
            display_statistics(numbers)

        elif choice == '9':
            # Выход
            print("👋 До свидания!")
            break

        else:
            print("❌ Неверный выбор! Пожалуйста, выберите опцию от 1 до 9.")


# Запуск программы
if __name__ == "__main__":
    main()