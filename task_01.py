import heapq

def min_cost_to_connect_cables(cable_lengths):
    """
    Знаходить мінімальні витрати на об'єднання кабелів, з'єднуючи їх по два.
    Витрати на з'єднання дорівнюють сумі довжин двох кабелів.
    
    Args:
        cable_lengths (list): Список довжин кабелів.
    
    Returns:
        int: Загальні мінімальні витрати на об'єднання.
    """
    if not cable_lengths:
        return 0
    
    # Створюємо купу з довжин кабелів. heapq у Python реалізує min-heap.
    heapq.heapify(cable_lengths)
    
    total_cost = 0
    
    # Поки в купі більше одного кабелю
    while len(cable_lengths) > 1:
        # Витягуємо два найменші кабелі
        first = heapq.heappop(cable_lengths)
        second = heapq.heappop(cable_lengths)
        
        # Витрати на їх з'єднання
        current_cost = first + second
        total_cost += current_cost
        
        # Додаємо утворений кабель назад у купу
        heapq.heappush(cable_lengths, current_cost)
        
    return total_cost

if __name__ == "__main__":
    cables = [4, 3, 2, 6]
    print(f"Кабелі: {cables}")
    result = min_cost_to_connect_cables(cables[:]) # Передаємо копію, бо функція змінює список
    print(f"Мінімальні витрати: {result}")
    
    # Перевірка іншого приклад
    cables2 = [1, 2, 3] # (1+2)=3, cost=3; [3,3] -> 3+3=6, cost=3+6=9.
    print(f"Кабелі: {cables2}")
    result2 = min_cost_to_connect_cables(cables2[:])
    print(f"Мінімальні витрати: {result2}")
