DROP DATABASE IF EXISTS shoes_db;
CREATE DATABASE shoes_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE shoes_db;

CREATE TABLE roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role_id INT NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    login VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    FOREIGN KEY (role_id) REFERENCES roles(id)
);

CREATE TABLE units (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE suppliers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL UNIQUE
);

CREATE TABLE manufacturers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL UNIQUE
);

CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL UNIQUE
);

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    article VARCHAR(30) NOT NULL UNIQUE,
    title VARCHAR(150) NOT NULL,
    unit_id INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    supplier_id INT NOT NULL,
    manufacturer_id INT NOT NULL,
    category_id INT NOT NULL,
    discount INT NOT NULL DEFAULT 0,
    stock INT NOT NULL DEFAULT 0,
    description TEXT,
    image_path VARCHAR(255),
    FOREIGN KEY (unit_id) REFERENCES units(id),
    FOREIGN KEY (supplier_id) REFERENCES suppliers(id),
    FOREIGN KEY (manufacturer_id) REFERENCES manufacturers(id),
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

CREATE TABLE pickup_points (
    id INT AUTO_INCREMENT PRIMARY KEY,
    address VARCHAR(255) NOT NULL
);

CREATE TABLE order_statuses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE orders (
    id INT PRIMARY KEY,
    order_date DATE NOT NULL,
    delivery_date DATE NOT NULL,
    pickup_point_id INT NOT NULL,
    client_id INT NULL,
    receive_code VARCHAR(20) NOT NULL,
    status_id INT NOT NULL,
    FOREIGN KEY (pickup_point_id) REFERENCES pickup_points(id),
    FOREIGN KEY (client_id) REFERENCES users(id),
    FOREIGN KEY (status_id) REFERENCES order_statuses(id)
);

CREATE TABLE order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id),
    UNIQUE KEY uq_order_product (order_id, product_id)
);

INSERT INTO roles(title) VALUES
('Администратор'), ('Менеджер'), ('Авторизированный клиент');

INSERT INTO users(role_id, full_name, login, password) VALUES
((SELECT id FROM roles WHERE title='Администратор'),'Никифорова Весения Николаевна','94d5ous@gmail.com','uzWC67'),
((SELECT id FROM roles WHERE title='Администратор'),'Сазонов Руслан Германович','uth4iz@mail.com','2L6KZG'),
((SELECT id FROM roles WHERE title='Администратор'),'Одинцов Серафим Артёмович','yzls62@outlook.com','JlFRCZ'),
((SELECT id FROM roles WHERE title='Менеджер'),'Степанов Михаил Артёмович','1diph5e@tutanota.com','8ntwUp'),
((SELECT id FROM roles WHERE title='Менеджер'),'Ворсин Петр Евгеньевич','tjde7c@yahoo.com','YOyhfR'),
((SELECT id FROM roles WHERE title='Менеджер'),'Старикова Елена Павловна','wpmrc3do@tutanota.com','RSbvHv'),
((SELECT id FROM roles WHERE title='Авторизированный клиент'),'Михайлюк Анна Вячеславовна','5d4zbu@tutanota.com','rwVDh9'),
((SELECT id FROM roles WHERE title='Авторизированный клиент'),'Ситдикова Елена Анатольевна','ptec8ym@yahoo.com','LdNyos'),
((SELECT id FROM roles WHERE title='Авторизированный клиент'),'Ворсин Петр Евгеньевич','1qz4kw@mail.com','gynQMT'),
((SELECT id FROM roles WHERE title='Авторизированный клиент'),'Старикова Елена Павловна','4np6se@mail.com','AtnDjr');

INSERT INTO units(title) VALUES ('шт.');
INSERT INTO suppliers(title) VALUES ('Kari'), ('Обувь для вас');
INSERT INTO manufacturers(title) VALUES ('Kari'), ('Marco Tozzi'), ('Рос'), ('Rieker'), ('Alessio Nesca'), ('CROSBY');
INSERT INTO categories(title) VALUES ('Женская обувь'), ('Мужская обувь');

INSERT INTO products(article,title,unit_id,price,supplier_id,manufacturer_id,category_id,discount,stock,description,image_path) VALUES
('А112Т4','Ботинки',(SELECT id FROM units WHERE title='шт.'),4990,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Kari'),(SELECT id FROM categories WHERE title='Женская обувь'),3,6,'Женские Ботинки демисезонные kari','images/1.jpg'),
('F635R4','Ботинки',(SELECT id FROM units WHERE title='шт.'),3244,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Marco Tozzi'),(SELECT id FROM categories WHERE title='Женская обувь'),2,13,'Ботинки Marco Tozzi женские демисезонные, размер 39, цвет бежевый','images/2.jpg'),
('H782T5','Туфли',(SELECT id FROM units WHERE title='шт.'),4499,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Kari'),(SELECT id FROM categories WHERE title='Мужская обувь'),4,5,'Туфли kari мужские классика MYZ21AW-450A, размер 43, цвет: черный','images/3.jpg'),
('G783F5','Ботинки',(SELECT id FROM units WHERE title='шт.'),5900,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Рос'),(SELECT id FROM categories WHERE title='Мужская обувь'),2,8,'Мужские ботинки Рос-Обувь кожаные с натуральным мехом','images/4.jpg'),
('J384T6','Ботинки',(SELECT id FROM units WHERE title='шт.'),3800,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Rieker'),(SELECT id FROM categories WHERE title='Мужская обувь'),2,16,'B3430/14 Полуботинки мужские Rieker','images/5.jpg'),
('D572U8','Кроссовки',(SELECT id FROM units WHERE title='шт.'),4100,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Рос'),(SELECT id FROM categories WHERE title='Мужская обувь'),3,6,'129615-4 Кроссовки мужские','images/6.jpg'),
('F572H7','Туфли',(SELECT id FROM units WHERE title='шт.'),2700,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Marco Tozzi'),(SELECT id FROM categories WHERE title='Женская обувь'),2,14,'Туфли Marco Tozzi женские летние, размер 39, цвет черный','images/7.jpg'),
('D329H3','Полуботинки',(SELECT id FROM units WHERE title='шт.'),1890,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Alessio Nesca'),(SELECT id FROM categories WHERE title='Женская обувь'),4,4,'Полуботинки Alessio Nesca женские 3-30797-47, размер 37, цвет: бордовый','images/8.jpg'),
('B320R5','Туфли',(SELECT id FROM units WHERE title='шт.'),4300,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Rieker'),(SELECT id FROM categories WHERE title='Женская обувь'),2,6,'Туфли Rieker женские демисезонные, размер 41, цвет коричневый','images/9.jpg'),
('G432E4','Туфли',(SELECT id FROM units WHERE title='шт.'),2800,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Kari'),(SELECT id FROM categories WHERE title='Женская обувь'),3,15,'Туфли kari женские TR-YR-413017, размер 37, цвет: черный','images/10.jpg'),
('S213E3','Полуботинки',(SELECT id FROM units WHERE title='шт.'),2156,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='CROSBY'),(SELECT id FROM categories WHERE title='Мужская обувь'),3,6,'407700/01-01 Полуботинки мужские CROSBY','images/picture.png'),
('E482R4','Полуботинки',(SELECT id FROM units WHERE title='шт.'),1800,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Kari'),(SELECT id FROM categories WHERE title='Женская обувь'),2,14,'Полуботинки kari женские MYZ20S-149, размер 41, цвет: черный','images/picture.png'),
('S634B5','Кеды',(SELECT id FROM units WHERE title='шт.'),5500,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='CROSBY'),(SELECT id FROM categories WHERE title='Мужская обувь'),3,0,'Кеды Caprice мужские демисезонные, размер 42, цвет черный','images/picture.png'),
('K345R4','Полуботинки',(SELECT id FROM units WHERE title='шт.'),2100,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='CROSBY'),(SELECT id FROM categories WHERE title='Мужская обувь'),2,3,'407700/01-02 Полуботинки мужские CROSBY','images/picture.png'),
('O754F4','Туфли',(SELECT id FROM units WHERE title='шт.'),5400,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Rieker'),(SELECT id FROM categories WHERE title='Женская обувь'),4,18,'Туфли женские демисезонные Rieker артикул 55073-68/37','images/picture.png'),
('G531F4','Ботинки',(SELECT id FROM units WHERE title='шт.'),6600,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Kari'),(SELECT id FROM categories WHERE title='Женская обувь'),12,9,'Ботинки женские зимние ROMER арт. 893167-01 Черный','images/picture.png'),
('J542F5','Тапочки',(SELECT id FROM units WHERE title='шт.'),500,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Kari'),(SELECT id FROM categories WHERE title='Мужская обувь'),13,0,'Тапочки мужские Арт.70701-55-67син р.41','images/picture.png'),
('B431R5','Ботинки',(SELECT id FROM units WHERE title='шт.'),2700,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Rieker'),(SELECT id FROM categories WHERE title='Мужская обувь'),2,5,'Мужские кожаные ботинки/мужские ботинки','images/picture.png'),
('P764G4','Туфли',(SELECT id FROM units WHERE title='шт.'),6800,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='CROSBY'),(SELECT id FROM categories WHERE title='Женская обувь'),15,15,'Туфли женские, ARGO, размер 38','images/picture.png'),
('C436G5','Ботинки',(SELECT id FROM units WHERE title='шт.'),10200,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Alessio Nesca'),(SELECT id FROM categories WHERE title='Женская обувь'),15,9,'Ботинки женские, ARGO, размер 40','images/picture.png'),
('F427R5','Ботинки',(SELECT id FROM units WHERE title='шт.'),11800,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Rieker'),(SELECT id FROM categories WHERE title='Женская обувь'),15,11,'Ботинки на молнии с декоративной пряжкой FRAU','images/picture.png'),
('N457T5','Полуботинки',(SELECT id FROM units WHERE title='шт.'),4600,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='CROSBY'),(SELECT id FROM categories WHERE title='Женская обувь'),3,13,'Полуботинки Ботинки черные зимние, мех','images/picture.png'),
('D364R4','Туфли',(SELECT id FROM units WHERE title='шт.'),12400,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Kari'),(SELECT id FROM categories WHERE title='Женская обувь'),16,5,'Туфли Luiza Belly женские Kate-lazo черные из натуральной замши','images/picture.png'),
('S326R5','Тапочки',(SELECT id FROM units WHERE title='шт.'),9900,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='CROSBY'),(SELECT id FROM categories WHERE title='Мужская обувь'),17,15,'Мужские кожаные тапочки "Профиль С.Дали"','images/picture.png'),
('L754R4','Полуботинки',(SELECT id FROM units WHERE title='шт.'),1700,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Kari'),(SELECT id FROM categories WHERE title='Женская обувь'),2,7,'Полуботинки kari женские WB2020SS-26, размер 38, цвет: черный','images/picture.png'),
('M542T5','Кроссовки',(SELECT id FROM units WHERE title='шт.'),2800,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Rieker'),(SELECT id FROM categories WHERE title='Мужская обувь'),18,3,'Кроссовки мужские TOFA','images/picture.png'),
('D268G5','Туфли',(SELECT id FROM units WHERE title='шт.'),4399,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Rieker'),(SELECT id FROM categories WHERE title='Женская обувь'),3,12,'Туфли Rieker женские демисезонные, размер 36, цвет коричневый','images/picture.png'),
('T324F5','Сапоги',(SELECT id FROM units WHERE title='шт.'),4699,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='CROSBY'),(SELECT id FROM categories WHERE title='Женская обувь'),2,5,'Сапоги замша Цвет: синий','images/picture.png'),
('K358H6','Тапочки',(SELECT id FROM units WHERE title='шт.'),599,(SELECT id FROM suppliers WHERE title='Kari'),(SELECT id FROM manufacturers WHERE title='Rieker'),(SELECT id FROM categories WHERE title='Мужская обувь'),20,2,'Тапочки мужские син р.41','images/picture.png'),
('H535R5','Ботинки',(SELECT id FROM units WHERE title='шт.'),2300,(SELECT id FROM suppliers WHERE title='Обувь для вас'),(SELECT id FROM manufacturers WHERE title='Rieker'),(SELECT id FROM categories WHERE title='Женская обувь'),2,7,'Женские Ботинки демисезонные','images/picture.png');

INSERT INTO pickup_points(address) VALUES
('420151, г. Лесной, ул. Вишневая, 32'),('125061, г. Лесной, ул. Подгорная, 8'),('630370, г. Лесной, ул. Шоссейная, 24'),('400562, г. Лесной, ул. Зеленая, 32'),('614510, г. Лесной, ул. Маяковского, 47'),('410542, г. Лесной, ул. Светлая, 46'),('620839, г. Лесной, ул. Цветочная, 8'),('443890, г. Лесной, ул. Коммунистическая, 1'),('603379, г. Лесной, ул. Спортивная, 46'),('603721, г. Лесной, ул. Гоголя, 41'),('410172, г. Лесной, ул. Северная, 13'),('614611, г. Лесной, ул. Молодежная, 50'),('454311, г.Лесной, ул. Новая, 19'),('660007, г.Лесной, ул. Октябрьская, 19'),('603036, г. Лесной, ул. Садовая, 4'),('394060, г.Лесной, ул. Фрунзе, 43'),('410661, г. Лесной, ул. Школьная, 50'),('625590, г. Лесной, ул. Коммунистическая, 20'),('625683, г. Лесной, ул. 8 Марта'),('450983, г.Лесной, ул. Комсомольская, 26'),('394782, г. Лесной, ул. Чехова, 3'),('603002, г. Лесной, ул. Дзержинского, 28'),('450558, г. Лесной, ул. Набережная, 30'),('344288, г. Лесной, ул. Чехова, 1'),('614164, г.Лесной, ул. Степная, 30'),('394242, г. Лесной, ул. Коммунистическая, 43'),('660540, г. Лесной, ул. Солнечная, 25'),('125837, г. Лесной, ул. Шоссейная, 40'),('125703, г. Лесной, ул. Партизанская, 49'),('625283, г. Лесной, ул. Победы, 46'),('614753, г. Лесной, ул. Полевая, 35'),('426030, г. Лесной, ул. Маяковского, 44'),('450375, г. Лесной ул. Клубная, 44'),('625560, г. Лесной, ул. Некрасова, 12'),('630201, г. Лесной, ул. Комсомольская, 17'),('190949, г. Лесной, ул. Мичурина, 26');

INSERT INTO order_statuses(title) VALUES ('Новый'), ('Завершен'), ('Отменен');

INSERT INTO orders(id,order_date,delivery_date,pickup_point_id,client_id,receive_code,status_id) VALUES
(1,'2025-02-27','2025-04-20',1,(SELECT id FROM users WHERE full_name='Степанов Михаил Артёмович' LIMIT 1),'901',(SELECT id FROM order_statuses WHERE title='Завершен')),
(2,'2022-09-28','2025-04-21',11,(SELECT id FROM users WHERE full_name='Никифорова Весения Николаевна' LIMIT 1),'902',(SELECT id FROM order_statuses WHERE title='Завершен')),
(3,'2025-03-21','2025-04-22',2,(SELECT id FROM users WHERE full_name='Сазонов Руслан Германович' LIMIT 1),'903',(SELECT id FROM order_statuses WHERE title='Завершен')),
(4,'2025-02-20','2025-04-23',11,(SELECT id FROM users WHERE full_name='Одинцов Серафим Артёмович' LIMIT 1),'904',(SELECT id FROM order_statuses WHERE title='Завершен')),
(5,'2025-03-17','2025-04-24',2,(SELECT id FROM users WHERE full_name='Степанов Михаил Артёмович' LIMIT 1),'905',(SELECT id FROM order_statuses WHERE title='Завершен')),
(6,'2025-03-01','2025-04-25',15,(SELECT id FROM users WHERE full_name='Никифорова Весения Николаевна' LIMIT 1),'906',(SELECT id FROM order_statuses WHERE title='Завершен')),
(7,'2025-03-30','2025-04-26',3,(SELECT id FROM users WHERE full_name='Сазонов Руслан Германович' LIMIT 1),'907',(SELECT id FROM order_statuses WHERE title='Завершен')),
(8,'2025-03-31','2025-04-27',19,(SELECT id FROM users WHERE full_name='Одинцов Серафим Артёмович' LIMIT 1),'908',(SELECT id FROM order_statuses WHERE title='Новый')),
(9,'2025-04-02','2025-04-28',5,(SELECT id FROM users WHERE full_name='Степанов Михаил Артёмович' LIMIT 1),'909',(SELECT id FROM order_statuses WHERE title='Новый')),
(10,'2025-04-03','2025-04-29',19,(SELECT id FROM users WHERE full_name='Степанов Михаил Артёмович' LIMIT 1),'910',(SELECT id FROM order_statuses WHERE title='Новый'));

INSERT INTO order_items(order_id,product_id,quantity) VALUES
(1,(SELECT id FROM products WHERE article='А112Т4'),2),(1,(SELECT id FROM products WHERE article='F635R4'),2),
(2,(SELECT id FROM products WHERE article='H782T5'),1),(2,(SELECT id FROM products WHERE article='G783F5'),1),
(3,(SELECT id FROM products WHERE article='J384T6'),10),(3,(SELECT id FROM products WHERE article='D572U8'),10),
(4,(SELECT id FROM products WHERE article='F572H7'),5),(4,(SELECT id FROM products WHERE article='D329H3'),4),
(5,(SELECT id FROM products WHERE article='А112Т4'),2),(5,(SELECT id FROM products WHERE article='F635R4'),2),
(6,(SELECT id FROM products WHERE article='H782T5'),1),(6,(SELECT id FROM products WHERE article='G783F5'),1),
(7,(SELECT id FROM products WHERE article='J384T6'),10),(7,(SELECT id FROM products WHERE article='D572U8'),10),
(8,(SELECT id FROM products WHERE article='F572H7'),5),(8,(SELECT id FROM products WHERE article='D329H3'),4),
(9,(SELECT id FROM products WHERE article='B320R5'),5),(9,(SELECT id FROM products WHERE article='G432E4'),1),
(10,(SELECT id FROM products WHERE article='S213E3'),5),(10,(SELECT id FROM products WHERE article='E482R4'),5);
