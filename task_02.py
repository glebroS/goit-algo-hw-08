import heapq

def merge_k_lists(lists):
    """
    Об'єднує k відсортованих списків в один відсортований список.
    
    Args:
        lists (list of list of int): Список відсортованих списків цілих чисел.
    
    Returns:
        list: Відсортований список, що містить всі елементи з вхідних списків.
    """
    min_heap = []
    merged_list = []
    
    # Ініціалізація купи першими елементами кожного списку.
    # Зберігаємо кортеж: (значення, індекс_списку, індекс_елемента_в_списку)
    for list_idx, lst in enumerate(lists):
        if lst: # Перевіряємо, чи список не пустий
            heapq.heappush(min_heap, (lst[0], list_idx, 0))
    
    while min_heap:
        val, list_idx, element_idx = heapq.heappop(min_heap)
        merged_list.append(val)
        
        # Якщо в списку, з якого взяли елемент, є ще елементи, додаємо наступний
        if element_idx + 1 < len(lists[list_idx]):
            next_val = lists[list_idx][element_idx + 1]
            heapq.heappush(min_heap, (next_val, list_idx, element_idx + 1))
            
    return merged_list

if __name__ == "__main__":
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    print(f"Вхідні списки: {lists}")
    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)
    
    # Додатковий тест з пустими списками
    lists2 = [[], [1, 2], [], [5, 10], [1]]
    print(f"Вхідні списки 2: {lists2}")
    merged_list2 = merge_k_lists(lists2)
    print("Відсортований список 2:", merged_list2)
