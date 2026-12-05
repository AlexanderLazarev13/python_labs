class Node:
    def __init__(self, value, next1=None):
        '''
        Узел односвязного списка.
        '''
        self.value = value
        self.next = next1


def ll_from_list(values: list) -> Node | None:
    '''
    Создание связного списка из обычного списка и возврат его головы.
    '''
    head = None
    for value in reversed(values): head = Node(value, head)
    return head


def ll_to_list(head: Node | None) -> list:
    '''
    Возврат значений узлов от головы к хвосту обычным списком.
    '''
    res = []
    cur = head
    while cur is not None:
        res.append(cur.value)
        cur = cur.next
    return res


def ll_length(head: Node | None) -> int:
    '''
    Подсчёт количества узлов проходом от головы.
    '''
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count


def ll_prepend(head: Node | None, value) -> Node:
    '''
    Добавление элемента в начало и возврат новой головы.
    Новый узел просто указывает на старую голову.
    '''
    return Node(value, head)


def ll_append(head: Node | None, value) -> Node:
    '''
    Добавление элемента в конец и возврат головы.
    Для пустого списка возвращается новый единственный узел.
    '''
    new_node = Node(value)
    if head is None:
        return new_node

    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value) -> Node:
    '''
    Вставка элемента так, чтобы он оказался на позиции idx, и возврат головы.
    '''
    if idx < 0 or idx > ll_length(head):
        raise IndexError(f'Индекс {idx} вне диапазона для списка длины {ll_length(head)}.')

    if idx == 0:
        return ll_prepend(head, value)

    prev = head
    for raz in range(idx - 1):
        prev = prev.next

    prev.next = Node(value, prev.next)
    return head


def ll_remove(head: Node | None, value) -> Node | None:
    '''
    Удаление первого вхождения value и возврат головы.
    '''
    if head is not None and head.value == value: return head.next

    prev = head
    while prev is not None and prev.next is not None:
        if prev.next.value == value:
            prev.next = prev.next.next
            return head
        prev = prev.next
    raise ValueError(f'Значения {value} нет в списке.')


def ll_reverse(head: Node | None) -> Node | None:
    '''
    Разворот списка на месте (без копирования значений).
    '''
    prev = None
    cur = head

    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur   
        cur = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    '''
    Строковое представление узла односвязного списка, для пустого списка - 'None'.
    '''
    if head is None: return 'None'

    parts = []
    cur = head
    while cur is not None:
        parts.append(f'[{cur.value}]')
        cur = cur.next
    return ' -> '.join(parts) + ' -> None'

def ll_middle(head: Node | None) -> Node | None:
    '''
    Поиск среднего узла за один проход двумя указателями.
    '''
    if head is None: return None

    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow

def ll_has_cycle(head: Node | None) -> bool:
    '''
    Проверка на наличие цикла в узле односвязного списка (алгоритм Флойда).
    '''
    if head is None: return False

    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow == fast: return True
    return False



class DoublyNode:
    def __init__(self, value, prev=None, next1=None):
        '''
        Двусвязный список.
        '''
        self.value = value
        self.prev = prev
        self.next = next1

def dll_from_list(values: list) -> DoublyNode | None:
    '''
    Создание двусвязного списка из обычного списка.
    '''
    if not values: return None

    head = DoublyNode(values[0])
    cur = head
    for v in values[1:]:
        new_node = DoublyNode(v)
        cur.next = new_node
        new_node.prev = cur
        cur = new_node
    return head

def dll_append(head: DoublyNode | None, value) -> DoublyNode | None:
    '''
    Добавляение узла в конец двусвязного списка.
    '''
    if head is None: return DoublyNode(value)
    
    cur = head
    while cur.next is not None:
        cur = cur.next
    new_node = DoublyNode(value)
    cur.next = new_node
    new_node.prev = cur
    return head

def dll_repr(head: DoublyNode | None) -> str:
    '''
    Строковое представление двусвязного списка.
    '''
    if head is None: return 'None'

    parts = []
    cur = head
    while cur is not None:
        parts.append(f'[{cur.value}]')
        if cur.next is not None:
            parts.append('<->')
        cur = cur.next
    return 'None <- ' + ' '.join(parts) + ' -> None'

if __name__ == '__main__':
    head = ll_from_list([1, 2, 3])
    print(f'Создание узла односвязного списка из обычного списка "head = ll_from_list([1, 2, 3])": {ll_repr(head)}')
    print(f'Подсчёт количества узлов (ll_length(head)): {ll_length(head)}')
    print('')

    lst = ll_to_list(head)
    print(f'Преобразование односвязного списка выше в обычный список {lst}')
    print('')

    head = ll_prepend(head, 0)
    print(f'односвязный список после ll_prepend(head, 0): {ll_repr(head)}')
    print('')

    head = ll_append(head, 4)
    print(f'односвязный список после ll_append(head, 4): {ll_repr(head)}')
    print('')

    head = ll_insert(head, 2, 5)
    print(f'односвязный список после ll_insert(head, 2, 5): {ll_repr(head)}')
    print('')

    head = ll_remove(head, 1)
    print(f'односвязный список после ll_remove(head, 1): {ll_repr(head)}')
    print('')

    head = ll_reverse(head)
    print(f'узел после ll_reverse(head): {ll_repr(head)}')
    print('-' * 64)
    print('Дополнительные функции (★):')
    print(f'поиск среднего узла (ll_middle(head)): {ll_repr(ll_middle(head))}')
    print('')
    print(f'проверка {ll_repr(head)} на цикл: {ll_has_cycle(head)}')
    print('-' * 64)
    print('Двусвязный список (★):')
    head1 = dll_from_list([1, 2, 3])
    print(f'Создание двусвязного списка из обычного списка "head1 = dll_from_list([1, 2, 3])": {dll_repr(head1)}')
    print('')

    head1 = dll_append(head1, 4)
    print(f'Двусвязный список после dll_append(head1, 4): {dll_repr(head1)}')
    print('')