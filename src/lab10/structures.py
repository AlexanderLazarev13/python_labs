from collections import deque

# функции для стека
def stack_push(st: list, item) -> None:
    '''
    Добавление элемента в стек.
    '''
    st.append(item)

def stack_pop(st: list):
    '''
    Снятие и возвращение верхнего элемента стека.
    Если стек пустой, ошибка - 'IndexError'.
    '''
    if not st:
        raise IndexError('Нельзя снять элемент: стек пуст.')
    return st.pop()

def stack_peek(st: list):
    '''
    Возвращение верхнего элемента стека.
    Если стек - пустой, None.
    '''
    if not st: return None
    return st[-1]

def stack_is_empty(st: list) -> bool:
    '''
    Проверка стека на пустоту:
    если пуст - True, если стек не пустой - False.
    '''
    return not st


# функции для очередей
def queue_enqueue(q: deque, item) -> None:
    '''
    Добавление в конец очереди элемента.
    '''
    q.append(item)

def queue_dequeue(q: deque):
    '''
    Взятие и возвращение первого элемента в очереди.
    Если очередь пуста, ошибка - 'IndexError'.
    '''
    if not q: raise IndexError('Нельзя взять элемент: очередь пуста.')
    return q.popleft()

def queue_peek(q: deque):
    '''
    Возвращение первого элемента очереди.
    Если очередь пуста - None.
    '''
    if not q:
        return None
    return q[0]

def queue_is_empty(q: deque) -> bool:
    '''
    Проверка очереди на пустоту:
    если пуста - True, если очередь не пустая - False.
    '''
    return not q


# задача на правильность закрытия скобок
def is_balanced(s: str) -> bool:
    '''
    Проверка на правильность скобочной последовательности для скобок (), [], {}.
    Остальные символы игнорируются.
    '''
    brackets = {')': '(', ']': '[', '}': '{'}
    stack = []

    for ch in s:
        if ch in '([{':
            stack_push(stack, ch)
        elif ch in brackets:
            if stack_is_empty(stack) or stack_pop(stack) != brackets[ch]:
                return False

    return stack_is_empty(stack)

# ★ задача на вычисление обратной польской записи
def rpn(expr: str) -> float:
    '''
    Вычисление выражения при помощи обратной польской записи стеком.
    '''
    stack = []
    operations = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b,
        }
    for s in expr.split():
        if s in operations:
            a = stack_pop(stack)
            b = stack_pop(stack)
            stack_push(stack, operations[s](a, b))
        else:
            stack_push(stack, float(s))

    if len(stack) != 1: raise ValueError('Невозможно вычислить выражение.')
    return stack[0]

if __name__ == '__main__':
    print('Стек')
    st = [1, 2, 3]
    print('st = [1, 2, 3]')
    stack_push(st, 4)
    print(f'st после stack_push(st, 4): {st}')
    print('')
    print(f'stack_pop: {stack_pop(st)}')
    print(f'st после stack_pop: {st}')
    print('')
    print(f'stack_peek: {stack_peek(st)}')
    print(f'st после stack_peek: {st}')
    print('')
    print(f'проверка на пустоту (stack_is_empty): {stack_is_empty(st)}')
    print(f'stack_peek([]): {stack_peek([])}')
    print('')
    try:
        stack_pop([])
    except IndexError as e:
        print('pop пустого стека -> IndexError:', e)

    print('-' * 64)

    print('Очередь')
    q = deque([1, 2, 3])
    print('q = deque([1, 2, 3])')
    queue_enqueue(q, 4)
    print(f'q после queue_enqueue(q, 4): {q}')
    print('')
    print(f'queue_dequeue(q): {queue_dequeue(q)}')
    print(f'q после queue_dequeue(q): {q}')
    print('')
    print(f'queue_peek(q): {queue_peek(q)}')
    print(f'q после queue_peek(q): {q}')
    print('')
    print(f'проверка на пустоту (queue_is_empty): {queue_is_empty(q)}')

    print('-' * 64)
    print('Задача на скобочную последовательность:')
    for text in ['([]{})', '([)]', '((', '', 'abc', '1(2)3']:
        print(f'{text} -> {is_balanced(text)}')

    print('-' * 64)
    print('★ Калькулятор обратной польской записи:')
    print(f'{"3 4 + 2 *"} -> {rpn("3 4 + 2 *")}')
