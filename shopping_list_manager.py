def create_shopping_list(file_name, shopping_list):
    try:
        with open(file_name, 'w') as file:
            for item in shopping_list:
                file.write(item + '\n')
        print('Shopping list created successfully.')
    except Exception as e:
        print('An error occurred: ', str(e))


def read_shopping_list(file_name):
    try:
        with open(file_name, 'r') as file:
            content = file.read()
            print('Shopping List:\n' + content)
    except Exception as e:
        print('An error occurred: ', str(e))


def append_to_shopping_list(file_name, new_items):
    try:
        with open(file_name, 'a') as file:
            for item in new_items:
                file.write(item + '\n')
        print('New items appended to the shopping list.')
    except Exception as e:
        print('An error occurred: ', str(e))


def read_shopping_list_line_by_line(file_name):
    try:
        with open(file_name, 'r') as file:
            for index, line in enumerate(file):
                print(f'Item {index+1}: {line.strip()}')
    except Exception as e:
        print('An error occurred: ', str(e))


def main():
    file_name = 'shopping_list.txt'
    initial_shopping_list = ['Milk', 'Bread', 'Eggs', 'Chicken']
    new_items = ['Rice', 'Sugar', 'Tea']

    create_shopping_list(file_name, initial_shopping_list)
    read_shopping_list(file_name)
    append_to_shopping_list(file_name, new_items)
    print('\nUpdated Shopping List:')
    read_shopping_list_line_by_line(file_name)

if __name__ == '__main__':
    main()