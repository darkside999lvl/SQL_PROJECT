CREATE DATABASE electronics_store;

-- Создание таблицы Категории

CREATE TABLE category(
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

-- создание табилцы Продукты

CREATE TABLE product(
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    price DECIMAL(10,2) NOT NULL CHECK(price > 0),
    quantity INT DEFAULT(0) CHECK(quantity >= 0),
    category_id INT,
    FOREIGN KEY(category_id)
    REFERENCES category(id)
);

-- Показать все категории
SELECT * FROM category;
-- Показать все товары
SELECT * FROM product;

TRUNCATE TABLE category RESTART IDENTITY;
TRUNCATE TABLE product RESTART IDENTITY

DROP TABLE product;
DROP TABLE category;



-- Добавление 10 категорий
INSERT INTO category (name) VALUES 
('Смартфоны'),
('Ноутбуки'),
('Компьютеры'),
('Комплектующие'),
('Бытовая техника'),
('Аудиотехника'),
('Смарт-часы и гаджеты'),
('Телевизоры'),
('Игровые консоли'),
('Сетевое оборудование');




INSERT INTO product (name, price, quantity, category_id) 
VALUES ('iPhone 15 Pro', 120000.00, 15, 1),
('Samsung Galaxy S24', 95000.00, 20, 1),
('Xiaomi 14 Ultra', 110000.00, 8, 1),
('POCO F6 Pro', 55000.00, 0, 1), 
('Google Pixel 8 Pro', 88000.00, 12, 1),
('OnePlus 12', 75000.00, 14, 1),
('Realme GT 5', 42000.00, 25, 1),
('Infinix NOTE 40', 18000.00, 50, 1),
('Tecno Camon 30', 22000.00, 30, 1),
('Honor Magic 6 Pro', 90000.00, 5, 1),
('MacBook Air M3', 140000.00, 10, 2),
('ASUS ROG Strix', 185000.00, 6, 2),
('Lenovo Legion 5', 130000.00, 0, 2), 
('HP Pavilion 15', 65000.00, 18, 2),
('Acer Nitro V', 85000.00, 22, 2),
('Huawei MateBook D16', 75000.00, 14, 2),
('MSI Cyborg 15', 98000.00, 9, 2),
('Dell XPS 13', 160000.00, 4, 2),
('Gigabyte G5', 89000.00, 11, 2),
('Xiaomi RedmiBook 15', 58000.00, 17, 2),
('Игровой ПК ZONE 51', 150000.00, 5, 3),
('Офисный ПК Intel Core i3', 32000.00, 25, 3),
('Компьютер для дизайна i7', 125000.00, 8, 3),
('Моноблок Apple iMac 24', 170000.00, 3, 3),
('Мини-ПК ASUS ExpertCenter', 45000.00, 12, 3),
('Неттоп Xiaomi Host', 38000.00, 15, 3),
('Игровой ПК HyperPC Strike', 290000.00, 2, 3),
('Кастомная водяная станция', 450000.00, 1, 3),
('ПК ARDOR GAMING Neo', 78000.00, 10, 3),
('Рабочая станция Dual Xeon', 350000.00, 0, 3),
('Видеокарта RTX 4060 Ti', 48000.00, 30, 4),
('Видеокарта RTX 4080 Super', 135000.00, 7, 4),
('Процессор Intel Core i5-14400', 22000.00, 40, 4),
('Процессор AMD Ryzen 7 7800X3D', 41000.00, 18, 4),
('Материнская плата B760 Gaming', 15000.00, 25, 4),
('Оперативная память DDR5 32GB', 13000.00, 60, 4),
('SSD NVMe M.2 1TB Kingston', 8500.00, 100, 4),
('Блок питания 750W Gold', 9500.00, 35, 4),
('Кулер для процессора AK620', 6000.00, 28, 4),
('Корпус LIAN LI O11 Dynamic', 16000.00, 0, 4),
('Робот-пылесос Roborock Q7', 38000.00, 14, 5),
('Кофемашина DeLonghi Magnifica', 45000.00, 9, 5),
('Микроволновая печь Samsung', 12000.00, 20, 5),
('Умный чайник Xiaomi Pro', 4500.00, 45, 5),
('Блендер Philips Avance', 8500.00, 33, 5),
('Мультиварка Redmond M90', 7000.00, 0, 5),
('Фен Dyson Airwrap', 55000.00, 11, 5),
('Электрогриль Tefal Optigrill', 19000.00, 16, 5),
('Увлажнитель воздуха Deerma', 3200.00, 50, 5),
('Вертикальный пылесос Dreame', 24000.00, 22, 5),
('Наушники Sony WH-1000XM5', 36000.00, 15, 6),
('AirPods Pro 2', 26000.00, 40, 6),
('Беспроводная колонка JBL Charge 5', 14500.00, 55, 6),
('Саундбар Samsung HW-Q600', 32000.00, 10, 6),
('Яндекс Станция Миди', 10500.00, 65, 6),
('Студийные мониторы KRK Rokit', 44000.00, 6, 6),
('Игровая гарнитура HyperX Cloud II', 90000.00, 28, 6),
('Проигрыватель винила Audio-Technica', 28000.00, 8, 6),
('Портативный ЦАП Fiio KA3', 8000.00, 0, 6),
('Колонки Edifier R1280T', 9500.00, 34, 6),
('Apple Watch Series 9', 42000.00, 20, 7),
('Samsung Galaxy Watch 6', 28000.00, 25, 7),
('Фитнес-браслет Xiaomi Mi Band 8', 3800.00, 150, 7),
('Смарт-часы Amazfit GTR 4', 16000.00, 30, 7),
('Детские часы с GPS Jet Kid', 4500.00, 40, 7),
('Garmin Fenix 7X Pro', 85000.00, 5, 7),
('Электронная книга Onyx Boox', 19000.00, 14, 7),
('Внешний аккумулятор 20000mAh', 3000.00, 90, 7),
('Умный трекер Apple AirTag', 3500.00, 0, 7),
('Кольцевая лампа со штативом', 2500.00, 70, 7),
('Телевизор LG OLED 55', 145000.00, 7, 8),
('Телевизор Samsung QLED 65', 115000.00, 10, 8),
('Телевизор Xiaomi TV A2 43', 26000.00, 25, 8),
('Телевизор TCL Mini-LED 55', 68000.00, 12, 8),
('Телевизор Sony BRAVIA 75', 240000.00, 3, 8),
('Телевизор Hisense Laser TV', 180000.00, 2, 8),
('Медиаплеер Xiaomi TV Stick 4K', 4800.00, 80, 8),
('Проектор XGIMI Horizon', 95000.00, 6, 8),
('Кронштейн для ТВ 32-55', 2200.00, 110, 8),
('Телевизор Яндекс с Алисой 50', 34000.00, 0, 8),
('PlayStation 5 Slim', 57000.00, 18, 9),
('Xbox Series X', 54000.00, 14, 9),
('Nintendo Switch OLED', 33000.00, 22, 9),
('Steam Deck OLED 512GB', 72000.00, 9, 9),
('Геймпад DualSense White', 7500.00, 45, 9),
('Геймпад Xbox Robot White', 6800.00, 50, 9),
('Зарядная станция для PS5', 3000.00, 35, 9),
('Подписка PS Plus 12 месяцев', 8500.00, 200, 9),
('Руль Logitech G29', 29000.00, 8, 9),
('VR-шлем Oculus Quest 3', 65000.00, 0, 9),
('Роутер TP-Link Archer AX55', 6500.00, 40, 10),
('Роутер ASUS RT-AX86U', 19000.00, 12, 10),
('Mesh-система Xiaomi Mesh System', 11000.00, 15, 10),
('Коммутатор D-Link 8 портов', 1500.00, 60, 10),
('Сетевой накопитель NAS Synology', 42000.00, 4, 10),
('Wi-Fi адаптер ASUS USB', 2500.00, 75, 10),
('Кабель LAN патч-корд 5м', 400.00, 300, 10),
('Усилитель сигнала TP-Link', 1800.00, 85, 10),
('4G Модем Huawei', 4500.00, 0, 10),
('Обжимной инструмент для кабеля', 1200.00, 40, 10);