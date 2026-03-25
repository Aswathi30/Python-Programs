from collections import Counter
list1 = ['john','kelly','peter','moses','peter']
count_peter = Counter(list1).get("peter")
print (f'the name peter appears in the list 'f'{count_peter} times')