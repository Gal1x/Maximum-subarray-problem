def find_max_subarray(nums):
    # Находит максимальную сумму непрерывного подмассива и сам подмассив
    if not nums:
        return 0, []
    
    max_current = max_global = nums[0]
    start = end = 0
    temp_start = 0
    
    for i in range(1, len(nums)):
        if nums[i] > max_current + nums[i]:
            max_current = nums[i]
            temp_start = i
        else:
            max_current = max_current + nums[i]
        
        if max_current > max_global:
            max_global = max_current
            start = temp_start
            end = i
    
    # Возвращаем сумму и сам подмассив
    return max_global, nums[start:end+1]

# Основная программа
print("Алгоритм Кадана - поиск максимального подмассива")
print("Вводите числа через пробел (например: -2 1 -3 4 -1 2 1 -5 4)")

try:
    # Ввод данных
    numbers = list(map(int, input("Введите числа: ").split()))
    
    if not numbers:
        print("Вы не ввели числа!")
    else:
        # Вычисляем результат
        max_sum, subarray = find_max_subarray(numbers)
        
        # Выводим результат
        print(f"Максимальная сумма: {max_sum}")
        print(f"Подмассив: {subarray}")
        
except ValueError:
    print("Ошибка: введите только целые числа, разделенные пробелами!")