def remove_duplicates(nums):
    if not nums:  # Если список пустой
        return 0

    slow = 0  # Указатель на место для записи уникального элемента

    for fast in range(1, len(nums)):  # fast - "быстрый" указатель
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]  # Переносим уникальный элемент на нужное место

    # Возвращаем длину новой части списка (slow + 1)
    return nums[:slow + 1]


# Проверяем
numbers = [1, 1, 2, 2, 2, 3, 4, 4]
unique_part = remove_duplicates(numbers)
print(unique_part)  # [1, 2, 3, 4]