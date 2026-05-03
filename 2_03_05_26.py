def get_cats_info(path):
    cats_info = []
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                clean_line = line.strip()
                
                if not clean_line:
                    continue

                parts = clean_line.split(',')
                
                if len(parts) == 3:
                    cat_id, name, age = parts

                    cats_info.append({
                        "id": cat_id,
                        "name": name,
                        "age": age
                    })
                else:
                    print(f"Попередження: Неправильний формат рядка (пропущено): {clean_line}")
                    
    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
    except Exception as e:
        print(f"Виникла непередбачувана помилка при читанні файлу: {e}")
        
    return cats_info

if __name__ == "__main__":

    test_file_path = "cats_file.txt"
    with open(test_file_path, "w", encoding="utf-8") as f:
        f.write("60b90c1c13067a15887e1ae1,Tayson,3\n")
        f.write("60b90c2413067a15887e1ae2,Vika,1\n")
        f.write("60b90c2e13067a15887e1ae3,Barsik,2\n")
        f.write("60b90c3b13067a15887e1ae4,Simon,12\n")
        f.write("60b90c4613067a15887e1ae5,Tessi,5\n")

    cats_info = get_cats_info(test_file_path)
    
    import pprint
    pprint.pprint(cats_info, sort_dicts=False)

    # [{'id': '60b90c1c13067a15887e1ae1', 'name': 'Tayson', 'age': '3'},
    #  {'id': '60b90c2413067a15887e1ae2', 'name': 'Vika', 'age': '1'},
    #  {'id': '60b90c2e13067a15887e1ae3', 'name': 'Barsik', 'age': '2'},
    #  {'id': '60b90c3b13067a15887e1ae4', 'name': 'Simon', 'age': '12'},
    #  {'id': '60b90c4613067a15887e1ae5', 'name': 'Tessi', 'age': '5'}] 
