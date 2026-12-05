import timeit
from collections import deque
from src.lab04.text_report import write_csv
from src.lab10.linked_list import ll_from_list, ll_prepend

def main():
    '''
    Измерение времени и сравнение стэка с очередью и узлом односвязного списка:
    - очередь: n раз list.pop(0) против n раз deque.popleft();
    - вставка в начало: n раз list.insert(0, x) против n раз head = ll_prepend(head, x).
    '''

    csv_rows = []

    for n in [10_000, 100_000]:
        lst = list(range(n))
        dq = deque(range(n))
        t_list = timeit.timeit(lambda: lst.pop(0), number=n)
        t_queue = timeit.timeit(lambda: dq.popleft(), number=n)
        csv_rows.append(('удаление слева', n, f'{t_list:.6f}', f'{t_queue:.6f}', f'{(t_list / t_queue):.3f}'))

        lst = list(range(n))
        l_lst = ll_from_list(list(range(n)))
        t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)
        t_linked_list = timeit.timeit(lambda: ll_prepend(l_lst, 1), number=n)
        csv_rows.append(('вставка в начало', n, f'{t_list:.6f}', f'{t_linked_list:.6f}', f'{(t_list / t_linked_list):.3f}'))

    header = ('operation', 'n', 'list', 'deque/ll', 'diff')
    write_csv(csv_rows, 'data/lab10/bench.csv', header=header)

    print(f'{'Operation':<16} | {'N':<8} | {'list':<10} | {'deque/ll':<10} | {'difference':<10}')
    print('-' * 65)
    for operation, n, t_list, t_other, diff in csv_rows:
        print(f'{operation:<16} | {n:<8} | {t_list:<10} | {t_other:<10} | {diff:<8}')

if __name__ == '__main__':
    main()