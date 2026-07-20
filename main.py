from sqlalchemy import *
from sqlalchemy.orm import *
# Создаем мотор
engine = create_engine("postgresql://postgres:12345@localhost/electronics_store")
# print('Связь: успешно подключено')
# Создаем родительский класс-таблиц
Base = declarative_base()
# Саму таблицу
#===== Таблица Категория - Эти классы для работы с таблицей sql
# не прибегая к сырым запросам,
# 
class Category(Base):#наследует родительский класс Base
    __tablename__ = 'category'
    
    id = Column(Integer, primary_key=True)
    name = Column(String)
    
    products =relationship("Product", back_populates='category', cascade="all, delete-orphan")# тут десйтвительно я попросил помощи у ИИ как связывать данные в алхимиии
#===== Таблица Продукт
class Product(Base):
    __tablename__ = 'product'
    
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Float)
    quantity = Column(Integer)
    category_id = Column(Integer, ForeignKey('category.id', ondelete='CASCADE'))
    
    category = relationship("Category", back_populates="products")# тут десйтвительно я попросил помощи у ИИ как связывать данные в алхимии
    
    
# Основной класс для выполнения наших точных и быстрых запросов
Session = sessionmaker(bind = engine)
# обьект нашего класса для выполнение запросов
session = Session()
# класс магазина
class Electronics_store:
    def __init__(self, session):
        self.session = session
    # методы Категорий
    
    def create_ctgr(self, name):#Создание категорий
        name_ct = name
        new_category = Category(name =name_ct)
        self.session.add(new_category)
        self.session.commit()
        print(f'Ваша запись {new_category.name}(id-{new_category.id}), успешно добавлена в базу данных')
    def show_all_category(self):
        all_category = session.query(Category).all()
        if  not all_category:#РазделКатегории-1.2 Показать все категории
            return False
        print('==== Все категории ====')
        numerate = 0
        for row in all_category:
            numerate +=1
            print(f"""{numerate}) ID:{row.id}  '{row.name}'""")
        return True
    def search_ctgr(self, id): #Поиск по id - категорию
        item = id
        search_item = session.get(Category, item)        
        if search_item:
            print(f'Найден в базе: \nid:{search_item.id}\nНазвание - {search_item.name}')
            return search_item
        else:
            print(f'Не найдена категория - {item}')
            return None
    def search_ctgr_id(self, id):# Для проверки category_id , есть ли такой в базе данных, чтобы не, потом поймешь если читаешь мой код, 
        id_ct = id
        ct_find = session.get(Category, id_ct)
        if not ct_find:
            return False
        return True
    def update_name_ctgr(self, id, new_name):#изменить название категория
        ct_id = id
        new_name_ct = new_name.strip()
        update_ct = session.get(Category, ct_id)
        update_ct.name = new_name_ct
        session.commit()
        print(f'Категория "{update_ct.name}"(id-{update_ct.id}), успешно обновлена')
    def delete_ctgr(self, id):
        ct_id = id
        dlt_ct = session.get(Category, ct_id) #Удалить категорию
        if not dlt_ct:
            return False
        if dlt_ct:
            self.session.delete(dlt_ct)
            self.session.commit()
            print(f'Категория - "{dlt_ct.name}" успешно удалена из базы данных')
           
    
    # методы Продукт
    def create_product(self, name: str, price: float, quantity: int, category_id: int): # добавить товар
        name_pr, price_pr, quantity_pr, category_id_pr = name, price, quantity, category_id
        
        new_product = Product(name = name_pr, price = price_pr, quantity = quantity_pr, category_id = category_id_pr)
        try:
            
            self.session.add(new_product)
            self.session.commit()
            
        except:
            print('Не найден ID категории')
            return None
        print(f'Продукт:ID:{new_product.id} "{new_product.name}", успешно добавлен')
    def show_all_products(self): #Просмотр всех товаров
        all_products = session.query(Product).all()
        if not all_products:
            return False
        print('==== Все товары ====')
        numerate = 0
        for row in all_products:
            numerate +=1
            print(f"{numerate}) ID:{row.id}  '{row.name}'  Цена:{row.price}  Кол-во:{row.quantity}  ID_Категории: {row.category_id}")
        return True
        
    def edit_price_product(self, id, new_price):#обновить цену товара
        id_pr, new_price_pr = id, new_price
        old_pr = session.get(Product, id)
        if not old_pr:
            return False
        oldprice = old_pr.price
        old_pr.price = new_price_pr
        self.session.commit()
        print(f'Старая цена: {oldprice} --> Новая цена: {old_pr.price}')
        print(f'Товар: Цена у товара - {old_pr.name}, успешно обновлена ')
    def edit_quantity_product(self, id, quantity):#изменить кол-во товара
        id_pr, new_quantity_pr = id, quantity
        old_quantity = session.get(Product, id_pr)
        
        if not old_quantity:
            return False
        old = old_quantity.quantity
        old_quantity.quantity = new_quantity_pr
        session.commit()
        print(f'Старое кол-во:{old}  --> Новое кол-во:{new_quantity_pr}')
        print('Изменение кол-во: успешно выполнено')
        return True
    def dlt_pr(self, id):#удаление товара по id
        id_pr = id
        delete_pr = session.get(Product, id_pr)
        if not delete_pr:
            return False
        delete_name = delete_pr.name
        if delete_pr:
            self.session.delete(delete_pr)
            self.session.commit()
            print(f'Товар - {delete_name}, удален ')
            print('Удаление: успешно выполнено')
            return True
    #Раздел Поиск
    def search_pr(self,id):#Поиск товара по id: общий  запрос, почти не связан с разделом поиск
        id_pr = id
        result_pr = session.get(Product, id_pr)
        if not result_pr:
            return False
        return result_pr
    def search_name_pr(self, name):#Поиск по названию товара
        name_pr = name
        product_item = session.query(Product).filter(Product.name ==name_pr).first()
        if not product_item:
            return False
        return product_item
    def search_name_ctgr(self, name):#Поиск по названию категорий
        name_ct = name
        category_item = session.query(Category).filter(Category.name ==name_ct).first()
        if not category_item:
            return False
        return category_item
    #Раздел фильтрация 
    
    def expensev_price(self, price):#Дороже указаной цены
        exp_price = price
        expstprices = select(Product).where(Product.price > exp_price)
        expensive_prices = session.scalars(expstprices).all()
        if not expensive_prices:
            return False
        return expensive_prices
    
    def poor_price(self, price):#Дешевле указаной цены
        por_price = price
        pr_price = select(Product).where(Product.price < por_price)
        poor_prices = session.scalars(pr_price).all()
        if not poor_prices:
            return False
        return poor_prices

    def notisnull(self):#Товары у которых хначение равняется 0
        notis = select(Product).where(Product.quantity == 0)
        result = session.scalars(notis).all()
        if not result:
            return False
        if result:
            return result
        
    def filtr_ct(self, name):#По названиию категории
        fltr = select(Product).join(Product.category).where(Category.name == name)
        filtr1 = session.scalars(fltr).all()
        if not filtr1:
            return False
        if filtr1:
            return filtr1
        
    #Раздел Сортировка
    
    def sort_esc(self):#Сортировка по возростанию
        sort_escs = select(Product).order_by(Product.price)
        result = session.scalars(sort_escs).all()
        if not result:
            print('Нету товаров на базе')
            return False
        if result:
            return result
    def sort_desc(self):#Сортировка по убываниб
        sort_escs = select(Product).order_by(desc(Product.price))
        result = session.scalars(sort_escs).all()
        if not result:
            print('Нету товаров на базе')
            return False
        if result:
            return result
    def sort_isname(self):
        srt = select(Product).order_by(Product.name)
        srt1 = session.scalars(srt).all()
        if not srt1:
            return False
        if srt1:
            return srt1
    #Relationsip получение связанных данных
    def data_relationship(self): # тут десйтвительно я попросил помощи у ИИ как связывать данные в алхимии
        prod = select(Product)
        prod2 = session.scalars(prod).all()
        if not prod2:
            print('Не нашли данные, и связанные данные')
            return False
        if prod2:
            return prod2
app = Electronics_store(session) # Обьект класса Магазин , для вызова функция для консоли

# Важные детали
error_word = 'Error: Введите цифры(не буквы, не пустые строки)!' # except Vallueerror
else_word = 'Error: Введите цифры из списка меню!\n'
error_pusto = 'Ошибка: строка пустая'
# Основной цикл консоли-приложения!!!
while True:
    try:# Первая проверка тип ошибки
            print('==== Магазин электроники "Алхимик" ====')
            print("""----------- Главное Меню(Админ) -----------
        1) Раздел 'Категории'
        2) Раздел 'Продукты'
        3) Раздел 'Поиск'
        4) Раздел 'Фильтрация'
        5) Раздел 'Сортировка'
        6) Получить связанные данные(Relationship)
        7) Завершить работу приложения
          """)
            pov = int(input('Выберите действие:'))#Главный выбор
            if pov == 1: ### Раздел Категории
                while True:#основной цикл Категорий
                    print("""==== Раздел 'Категория' ====""")
                    print("""1) Создать новую категорию
2) Показать все категории
3) Поиск категории по id
4) Обновить(изменить) категорию
5) Удалить категорию
6) Назад
                          """)
                    try:
                        pov_category = int(input('Выберите действие: '))#Выбор категорий
                        if pov_category ==1: #Создать категорию
                            print('--- Создать "Категорию" ---')
                            pov_name_ct = input('Введите название для "Категории": ')
                            if pov_name_ct and pov_name_ct.strip():
                                app.create_ctgr(pov_name_ct)
                            else:
                                print(error_pusto)    
                        elif pov_category == 2:#Показать все категории
                            
                            res = app.show_all_category()
                            if not res:
                                print('Список категорий пуст')
                                break
                            
                        elif pov_category == 3:# Поиск по id категории
                            while True:
                                print('--- Поиск по id ---')
                                try:
                                    pov_search_ctgr = int(input('Введите id или 0(Выйти):'))
                                    if pov_search_ctgr ==0:
                                        break
                                    elif pov_search_ctgr != 0 :
                                        app.search_ctgr(pov_search_ctgr)
                                        
                                    else:
                                        print(else_word)
                                except ValueError:
                                    print(error_word)
                                    
                        elif pov_category == 4:# Обновление имя категории по id
                            while True:
                                print('--- Изменить название "Категории" ---')
                                try:
                                    pov_upd_id = int(input('Введите id или 0(Выйти): '))
                                    id_ct = pov_upd_id
                                    if id_ct ==0:
                                        break
                                    elif id_ct ==' ':
                                        print(error_pusto)
                                    result = app.search_ctgr(pov_upd_id)
                                    if result:
                                        pov_upd_newname = input('Введите новое имя: ')
                                        if pov_upd_newname and pov_upd_newname.strip():
                                            app.update_name_ctgr(id_ct,pov_upd_newname)
                                            break
                                        elif pov_upd_newname =='':
                                            print(error_pusto)
                                            continue
                                    else:
                                        print('Такой категории нет пока что, можете добавить в разделе "Создать категорию"')
                                    
                                    
                                    
                                except ValueError:
                                    print(error_word)
                        elif pov_category == 5:#удаление категории по id
                            while True:
                                print('--- Удаление категории ---')
                                try:
                                    pov_dlt_id = int(input('Введите id или 0(Выйти): '))
                                    if pov_dlt_id ==0:
                                        break
                                    result_dlt = app.search_ctgr(pov_dlt_id)
                                    if not result_dlt:
                                        print('Не удалось удалить')
                                        break
                                    if result_dlt:
                                        try:
                                            askyesno = int(input('Вы действительно хотите удалить? да-1, нет-0: '))
                                            if askyesno ==1:
                                                app.delete_ctgr(pov_dlt_id)
                                            elif askyesno ==0:
                                                print('Удаление: отменено')
                                                break
                                            
                                            else:
                                                print(else_word)
                                        except ValueError:
                                            print(error_word)
                                            print('Удаление отменена')
                                            
                                except ValueError:
                                    print(error_word)
                        elif pov_category == 6:#
                            print('Вы покинули "Раздел категории"')
                            break
                        else:
                            print(else_word) 
                    except ValueError:
                        print(error_word)
            elif pov == 2:### Раздел Продукты
                while True: # основной цикл Продуктов
                    print("""==== Раздел 'Товары'====
                  """)
                    print("""1) Добавить новый товар
2) Показать список всех товаров
3) Изменить цену - товара
4) Изменить количество - товара
5) Удалить товар
6) Назад
                          """)
                    try:
                        pov_product = int(input('Выберите действие: '))#Выбор Продукт
                        if pov_product ==1: #добавить новый товар
                            print('--- Добавить товар ---')
                            # app.show_all_category()
                            while True:
                                try:
                                    name_pr = input('Введите название товара: ')
                                    price_pr = float(input('Введите цену товара: '))
                                    quantity_pr = int(input('Введите количество товара: '))
                                    app.show_all_category()
                                    category_id_pr = int(input('Введите ID категории для этого товара: '))
                                    if not name_pr or not name_pr.strip():
                                        print('Строка "Название", не должен быть пустым')
                                    else:
                                        resuld_id = app.search_ctgr_id(category_id_pr)
                                        if  not resuld_id :
                                            print(f'Категория с номеро ID-{category_id_pr}, не найден')
                                            print('Добавление товара: отменено')
                                            break
                                        else:
                                            res = app.create_product(name = name_pr, price = price_pr, quantity=quantity_pr, category_id=category_id_pr)
                                            break
                                except ValueError:
                                    print('Ошибка ввода: Вы написали буквы, вместо цифры')
                                    print('Запись данных отменена: введите заново')
                                    break
                        elif pov_product == 2:#показать список всех товаров
                            result = app.show_all_products()
                            if not result:
                                print('Error: список товаров пустой(NULL), сперва заполните таблицу товарами')
                                break
                            
                        elif pov_product == 3:#изменить цену товара
                            print('--- Изменить цену товара ---')
                            try:
                                pov_editprice_pr = int(input('Введите ID товара: '))
                                result = app.search_pr(pov_editprice_pr)
                                if not result:
                                    print(f'Hе найден товар с таким ID-{pov_editprice_pr}')
                                    print('Изменение цены: отменено')
                                    break
                                
                                print(f'Товар:{result.name}, цена: {result.price}')
                                new_price = float(input('Введите новую цену: '))
                                if not new_price:
                                    print('Пустая строка')
                                res =app.edit_price_product(pov_editprice_pr,new_price)
                            except ValueError:
                                print(error_word)
                                print('Изменение цены: отменено')
                        elif pov_product == 4:#изменить количество товара
                            print('--- Изменить кол-во товара ---')
                            try:
                                pov_editquantity_id = int(input('Введите ID товара: '))
                                result = app.search_pr(pov_editquantity_id)
                                if not result:
                                    print(f'Hе найден товар с таким ID-{pov_editquantity_id}')
                                    print('Изменение кол-во: отменено')
                                    break
                                print(f'Товар:{result.name}, кол-во: {result.quantity}')
                                new_quantity = int(input('Введите новое кол-во товара: '))
                                res = app.edit_quantity_product(pov_editquantity_id, new_quantity)
                                    
                            except ValueError:
                                print(error_word)
                        elif pov_product == 5:#удалить товар
                            print('--- Удаление товара ---')
                            try:
                                pov_dlt_pr = int(input('Введите ID товара: '))
                                search = app.search_pr(pov_dlt_pr)
                                if not search:
                                    print(f'Hе найден товар с таким ID-{pov_dlt_pr}')
                                    print('Удаление: отменено')
                                    break
                                print(f'Товар:{search.name}')
                                print('Вы действительно хотите удалить?')
                                askyesno = int(input('Введите: да-1, нет-0: '))
                                if askyesno ==0:
                                    print('Удаление: отменено')
                                    break
                                else:
                                    res = app.dlt_pr(pov_dlt_pr)
                                    if not res:
                                        print('Удаление: отменено')
                                        break
                                    
                            except ValueError:
                                print(error_word)
                        elif pov_product == 6:#назад
                            break
                        else:
                            print(else_word) 
                    except ValueError:
                        print(error_word)
                    
            elif pov == 3:#Раздел Поиск
                while True:
                    print('=== Раздел Поиск ===')
                    print("""1) Поиск товара по названию
2) Поиск категории по названию
3) Назад
                      """)
                    try:
                        pov_search = int(input('Введите действие: '))
                        if pov_search ==1:#поиск товара по названию
                            print('--- Поиск товара по названию ---')
                            while True:
                                pov_search_name = input('Введите название товара: ')
                                if  not pov_search_name or not pov_search_name.strip():
                                    print('Пустая строка: заполните строку')
                                    break
                                result = app.search_name_pr(pov_search_name)
                                if not result:
                                    print(f'Товар с названием {pov_search_name}, не найден')
                                    break
                                
                                print(f'Товар:ID-{result.id} {result.name}, цена: {result.price}, кол-во:  {result.quantity}, ID-категорий: {result.category_id}')    
                                print('Поиск: успещно завершен')
                                break
                        elif pov_search ==2:#поис категорий по названию
                            while True:
                                
                                print('--- Поиск по названию категорий ---')
                                pov_name_ct = input('Введите название категорий: ')
                                if not pov_name_ct or not pov_name_ct.strip():
                                    print('Пустая строка, пожалуйста пишите текстом')
                                    print('Поиск по названию: отменен')
                                    break
                                pov_clean1 = pov_name_ct.strip().capitalize()
                                result = app.search_name_ctgr(pov_clean1)
                                if not result:
                                    print(f'Категория с названием {pov_name_ct}, не найден')
                                    break
                                print(f'Категория: {result.name}, ID-{result.id}')
                                break
                        elif pov_search ==3: #Назад
                            break
                        else:
                            print(else_word)
                    except ValueError:
                        print(error_word)
            elif pov == 4:# Раздел Фильтрация
                while True:
                    print('=== Раздел Фильтрация ===')
                    print("""1) Дороже указаной цены
2) Дешевле указаной цены
3) По определенной категории
4) Товары, которых нет в наличии
5) Назад
""")                
                    pov_filtr = int(input('Выберите действие: '))
                    if pov_filtr == 1:#Дороже указаной цены
                        print('--- Фильтрация: Дороже указаной цены ---')
                        try:
                            pov_filtr_exp_price = int(input('Введите цену: '))
                                
                            result = app.expensev_price(pov_filtr_exp_price)
                            if not result:
                                print(f'Нету товаров выше указаной цены: {pov_filtr_exp_price}')
                                print('Фильтрация: Введите другое значение')
                            
                            if result:
                                numerate = 0
                                for row in result:
                                    numerate +=1
                                    print(f"{numerate}) ID:{row.id}  '{row.name}'  Цена:{row.price}  Кол-во:{row.quantity}  ID_Категории: {row.category_id}")
                                print('Фильтрация: успешно выполнена')
                        except ValueError:
                            print(error_word)
                            
                    elif pov_filtr == 2:#Дешевле указаной цены
                        print('--- Фильтрация: Дешевле указаной цены ---')
                        try:
                            pov_filtr_porprice = int(input('Введите цену: '))
                            result = app.poor_price(pov_filtr_porprice)
                            if not result:
                                print(f'Нету товаров выше указаной цены: {pov_filtr_porprice}')
                                print('Фильтрация: Введите другое значение')
                            if result:
                                numerate = 0
                                for row in result:
                                    numerate +=1
                                    print(f"{numerate}) ID:{row.id}  '{row.name}'  Цена:{row.price}  Кол-во:{row.quantity}  ID_Категории: {row.category_id}")
                                print('Фильтрация: успешно выполнена')
                            
                        except ValueError:
                            print(error_word)
                    elif pov_filtr == 3:#По определенной категории
                        print('--- Поиск товаров по категории ---')
                        app.show_all_category()
                        pov_filtrname = input('Введите название категории: ')
                        pov_clean = pov_filtrname.strip().capitalize()
                        if not pov_clean:
                            print('Пустая строка, пожалуйста заполните строку')
                        else:
                            res = app.filtr_ct(pov_clean)
                            if not res:
                                print('Фильтрация: Не нашли категорию или данные, для фильтрации')
                            if res:
                                numerate = 0
                                for fltr_n in res:
                                    print(f"{numerate}) ID:{fltr_n.id}  '{fltr_n.name}'  Цена:{fltr_n.price}  Кол-во:{fltr_n.quantity}  ID_Категории: {fltr_n.category.name}")
                                print('Фильтрация: успешно выполнена')
                    elif pov_filtr == 4:#Товары которых нет
                        print('--- Товары, которых нет в наличии  ---')
                        res = app.notisnull()
                        if not res:
                            print('Нету товаров с 0 - количеством')
                        if res:
                            numerate = 0
                            for row in res:
                                numerate +=1
                                print(f"{numerate}) ID:{row.id}  '{row.name}'  Цена:{row.price}  Кол-во:{row.quantity}  ID_Категории: {row.category_id}")
                            print('Фильтрация: успешно выполнена')
                                
                    elif pov_filtr ==5:
                        break
                    else:
                        print(else_word)
                    
                
            elif pov == 5:# Раздел Сортировка
                while True:
                    print('=== Раздел Сортировака ===')
                    print('1) По возрастанию цены')
                    print('2) По убыванию цены')
                    print('3) По названию(А-Я)')
                    print('4) Назад')
                    pov_sort = int(input('Введите действие: '))
                    if pov_sort ==1:#По возрастанию
                        print('---Сортировка товаров по возрастанию ---')
                        res = app.sort_esc()
                        if not res:
                            print('Нету товаров для сортировки')
                            break
                        if res:
                            numerate = 0
                            for row in res:
                                numerate +=1
                                print(f'{numerate}) ID-{row.id}, "{row.name}", Цена: {row.price}, Кол-во: {row.quantity}')
                            
                    elif pov_sort ==2:#По убыванию
                        print('---Сортировка товаров по убыванию ---')
                        res = app.sort_desc()
                        if not res:
                            print('Нету товаров для сортировки')
                            break
                        if res:
                            numerate = 0
                            for row in res:
                                numerate +=1
                                print(f'{numerate}) ID-{row.id}, "{row.name}", Цена: {row.price}, Кол-во: {row.quantity}')
                    elif pov_sort ==3:#По названию
                        print('---Сортировка товаров по названию ---')
                        result = app.sort_isname()
                        if not result:
                            print('Нету данных для сортировки по названию')
                        if result:
                            numerate = 0
                            for i in result:
                                numerate +=1
                                print(f'{numerate}) ID-{i.id}, "{i.name}", Цена: {i.price}, Категория: {i.category.name}')
                    elif pov_sort ==4:#Назад
                        break
                    else:
                        print(else_word)
            elif pov == 6:# Получить связанные данные(Relationship)
                ress = app.data_relationship()
                if not ress:
                    print('Ошибка: что то не так с базой')
                if ress:
                    for product in ress:
                        print(f"Товар: {product.name}")
                        # Благодаря relationship вытаскиваем имя категории напрямую!
                        print(f"Категория: {product.category.name}") 
                        print(f"Цена: {product.price} | Количество: {product.quantity}")
                        print("-" * 20)
            elif pov == 7:#Выход из приложения
                print('Спасибо и досвидание')
                break
            else:
                print('Введите цифры из списка меню\n')
    except ValueError as e:
            print(error_word)