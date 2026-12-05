INSERT INTO customers (id, name, phone, email) VALUES
(1, 'James Miller', '9195550101', 'james@example.com'),
(2, 'Sarah Johnson', '9195550102', 'sarah@example.com'),
(3, 'Michael Brown', '9195550103', 'michael@example.com'),
(4, 'Emily Davis', '9195550104', 'emily@example.com'),
(5, 'David Wilson', '9195550105', 'david@example.com'),
(6, 'Olivia Martinez', '9195550106', 'olivia@example.com'),
(7, 'Daniel Garcia', '9195550107', 'daniel@example.com'),
(8, 'Sophia Rodriguez', '9195550108', 'sophia@example.com'),
(9, 'Matthew Anderson', '9195550109', 'matthew@example.com'),
(10, 'Isabella Thomas', '9195550110', 'isabella@example.com');

INSERT INTO ingredients (id, name, amount, unit) VALUES
(1, 'Bread', 500.00, 'slices'),
(2, 'Chicken', 3000.00, 'grams'),
(3, 'Lettuce', 2000.00, 'grams'),
(4, 'Tomato', 2000.00, 'grams'),
(5, 'Cheese', 1500.00, 'grams'),
(6, 'Beef Patty', 2000.00, 'pieces'),
(7, 'Potatoes', 5000.00, 'grams'),
(8, 'Lemon', 1000.00, 'grams'),
(9, 'Avocado', 1500.00, 'grams'),
(10, 'Tortilla', 200.00, 'pieces'),
(11, 'Onion', 1500.00, 'grams'),
(12, 'Bacon', 1000.00, 'grams'),
(13, 'Pickles', 800.00, 'grams'),
(14, 'Milk', 2000.00, 'ml'),
(15, 'Butter', 1000.00, 'grams'),
(16, 'Flour', 3000.00, 'grams'),
(17, 'Sugar', 2000.00, 'grams'),
(18, 'Eggs', 100, 'pieces'),
(19, 'Mushrooms', 1200.00, 'grams'),
(20, 'Spinach', 1000.00, 'grams');

INSERT INTO menu_items
(id, name, description, price, calories, category,
 is_vegetarian, is_vegan, is_gluten_free)
VALUES
(1, 'Classic Burger', 'Beef patty with lettuce, tomato, and cheese', 10.99, 650, 'Burger', FALSE, FALSE, FALSE),
(2, 'Grilled Cheese', 'Toasted bread with melted cheese', 8.99, 450, 'Sandwich', TRUE, FALSE, FALSE),
(3, 'Chicken Sandwich', 'Grilled chicken with lettuce and tomato', 11.99, 550, 'Sandwich', FALSE, FALSE, FALSE),
(4, 'Veggie Wrap', 'Fresh vegetables and avocado in a tortilla', 9.49, 400, 'Wrap', TRUE, TRUE, FALSE),
(5, 'French Fries', 'Crispy fried potatoes', 3.49, 320, 'Side', TRUE, TRUE, TRUE),
(6, 'Lemonade', 'Freshly squeezed lemonade', 2.99, 120, 'Drink', TRUE, TRUE, TRUE),
(7, 'Garden Salad', 'Lettuce, tomato, and avocado salad', 8.49, 280, 'Salad', TRUE, TRUE, TRUE),
(8, 'Bacon Burger', 'Beef patty with bacon, cheese, and pickles', 12.99, 780, 'Burger', FALSE, FALSE, FALSE),
(9, 'Mushroom Swiss Burger', 'Beef patty with mushrooms and Swiss cheese', 13.49, 720, 'Burger', FALSE, FALSE, FALSE),
(10, 'Chicken Wrap', 'Grilled chicken and vegetables in a tortilla', 10.49, 480, 'Wrap', FALSE, FALSE, FALSE),
(11, 'Onion Rings', 'Crispy battered onion rings', 4.49, 350, 'Side', TRUE, TRUE, FALSE),
(12, 'Spinach Salad', 'Fresh spinach with tomato and avocado', 9.49, 260, 'Salad', TRUE, TRUE, TRUE),
(13, 'Chocolate Pancakes', 'Pancakes with chocolate and butter', 7.99, 520, 'Breakfast', TRUE, FALSE, FALSE),
(14, 'Bacon Sandwich', 'Toasted bread with bacon and cheese', 9.99, 600, 'Sandwich', FALSE, FALSE, FALSE);

INSERT INTO promotions
(id, code, discount_percent, expiration_date)
VALUES
(1, 'WELCOME10', 10.00, '2027-12-31 23:59:59'),
(2, 'SAVE15', 15.00, '2027-06-30 23:59:59'),
(3, 'SUMMER5', 5.00, '2027-08-31 23:59:59'),
(4, 'FREESHIP', 10.00, '2027-12-31 23:59:59'),
(5, 'NEWUSER20', 20.00, '2027-09-30 23:59:59'),
(6, 'LUNCH10', 10.00, '2027-10-31 23:59:59'),
(7, 'WEEKEND15', 15.00, '2027-11-30 23:59:59'),
(8, 'HOLIDAY5', 5.00, '2027-12-25 23:59:59');

INSERT INTO resources (id, item, amount) VALUES
(1, 'Paper Bags', 200),
(2, 'Napkins', 1000),
(3, 'Plastic Cups', 300),
(4, 'Food Containers', 250),
(5, 'Straws', 500),
(6, 'Plastic Forks', 400),
(7, 'Plastic Spoons', 400),
(8, 'Paper Plates', 350),
(9, 'Cleaning Gloves', 150),
(10, 'Takeout Boxes', 300);

INSERT INTO orders
(id, customer_id, tracking_number, customer_name, customer_phone,
 customer_address, order_type, status, order_date,
 subtotal, discount, total_price)
VALUES
(1, 1, 'TRACK-1001', 'James Miller', '9195550101', '123 Main Street', 'Pickup', 'Completed', '2026-12-01 12:30:00', 16.97, 0.00, 16.97),
(2, 2, 'TRACK-1002', 'Sarah Johnson', '9195550102', '456 Oak Avenue', 'Delivery', 'Completed', '2026-12-01 13:15:00', 17.98, 1.80, 16.18),
(3, 3, 'TRACK-1003', 'Michael Brown', '9195550103', '789 Pine Road', 'Pickup', 'Preparing', '2026-12-02 11:45:00', 15.47, 0.95, 14.52),
(4, 4, 'TRACK-1004', 'Emily Davis', '9195550104', '321 Lake Drive', 'Delivery', 'Pending', '2026-12-02 12:00:00', 15.48, 0.00, 15.48),
(5, 5, 'TRACK-1005', 'David Wilson', '9195550105', '654 Hill Street', 'Pickup', 'Completed', '2026-12-02 12:20:00', 16.98, 0.00, 16.98),
(6, 6, 'TRACK-1006', 'Olivia Martinez', '9195550106', '111 Maple Street', 'Delivery', 'Completed', '2026-12-03 11:30:00', 23.48, 2.35, 21.13),
(7, 7, 'TRACK-1007', 'Daniel Garcia', '9195550107', '222 Cedar Avenue', 'Pickup', 'Preparing', '2026-12-03 12:15:00', 17.48, 0.00, 17.48),
(8, 8, 'TRACK-1008', 'Sophia Rodriguez', '9195550108', '333 Birch Road', 'Delivery', 'Completed', '2026-12-03 13:00:00', 22.48, 3.37, 19.11),
(9, 9, 'TRACK-1009', 'Matthew Anderson', '9195550109', '444 Walnut Drive', 'Pickup', 'Pending', '2026-12-04 11:00:00', 18.48, 0.00, 18.48),
(10, 10, 'TRACK-1010', 'Isabella Thomas', '9195550110', '555 Pine Street', 'Delivery', 'Completed', '2026-12-04 12:30:00', 20.48, 1.02, 19.46),
(11, 1, 'TRACK-1011', 'James Miller', '9195550101', '123 Main Street', 'Pickup', 'Completed', '2026-12-04 13:00:00', 14.48, 0.00, 14.48),
(12, 2, 'TRACK-1012', 'Sarah Johnson', '9195550102', '456 Oak Avenue', 'Delivery', 'Preparing', '2026-12-04 13:30:00', 25.98, 2.60, 23.38),
(13, 3, 'TRACK-1013', 'Michael Brown', '9195550103', '789 Pine Road', 'Pickup', 'Completed', '2026-12-04 14:00:00', 16.48, 0.00, 16.48),
(14, 4, 'TRACK-1014', 'Emily Davis', '9195550104', '321 Lake Drive', 'Delivery', 'Pending', '2026-12-04 14:30:00', 19.48, 0.97, 18.51),
(15, 5, 'TRACK-1015', 'David Wilson', '9195550105', '654 Hill Street', 'Pickup', 'Completed', '2026-12-04 15:00:00', 21.48, 0.00, 21.48);

INSERT INTO recipes (id, menu_item_id, ingredient_id, quantity_need) VALUES
(1, 1, 6, 1),
(2, 1, 3, 30),
(3, 1, 4, 30),
(4, 1, 5, 20),
(5, 2, 1, 2),
(6, 2, 5, 50),
(7, 3, 2, 150),
(8, 3, 1, 2),
(9, 3, 3, 30),
(10, 3, 4, 30),
(11, 4, 10, 1),
(12, 4, 3, 30),
(13, 4, 4, 30),
(14, 4, 9, 50),
(15, 5, 7, 150),
(16, 6, 8, 50),
(17, 7, 3, 80),
(18, 7, 4, 50),
(19, 7, 9, 50),
(20, 8, 6, 1),
(21, 8, 12, 40),
(22, 8, 5, 20),
(23, 8, 13, 15),
(24, 9, 6, 1),
(25, 9, 19, 50),
(26, 9, 5, 30),
(27, 10, 2, 150),
(28, 10, 10, 1),
(29, 10, 3, 30),
(30, 10, 4, 30),
(31, 11, 11, 100),
(32, 12, 20, 80),
(33, 12, 4, 50),
(34, 12, 9, 40),
(35, 13, 16, 100),
(36, 13, 14, 100),
(37, 13, 17, 20),
(38, 13, 18, 1),
(39, 13, 15, 10),
(40, 14, 1, 2),
(41, 14, 12, 50),
(42, 14, 5, 30);

INSERT INTO order_details
(id, order_id, menu_item_id, quantity, unit_price)
VALUES
(1, 1, 1, 1, 10.99),
(2, 1, 5, 1, 3.49),
(3, 1, 6, 1, 2.49),
(4, 2, 2, 2, 8.99),
(5, 3, 4, 1, 9.49),
(6, 3, 6, 2, 2.99),
(7, 4, 3, 1, 11.99),
(8, 4, 5, 1, 3.49),
(9, 5, 7, 2, 8.49),
(10, 6, 8, 1, 12.99),
(11, 6, 5, 3, 3.49),
(12, 7, 10, 1, 10.49),
(13, 7, 6, 2, 2.99),
(14, 8, 9, 1, 13.49),
(15, 8, 11, 2, 4.49),
(16, 9, 12, 2, 9.49),
(17, 10, 13, 2, 7.99),
(18, 10, 6, 1, 2.99),
(19, 11, 14, 1, 9.99),
(20, 11, 5, 1, 3.49),
(21, 12, 8, 2, 12.99),
(22, 13, 7, 1, 8.49),
(23, 13, 6, 2, 2.99),
(24, 14, 10, 1, 10.49),
(25, 14, 11, 2, 4.49),
(26, 15, 9, 1, 13.49),
(27, 15, 5, 2, 3.49);

INSERT INTO order_promotions (order_id, promotion_id) VALUES
(2, 1),
(3, 3),
(6, 4),
(8, 2),
(10, 8),
(12, 1),
(14, 6),
(15, 7);

INSERT INTO payments
(payment_id, order_id, payment_type, card_4digits,
 transaction_id, transaction_status, amount, payment_date)
VALUES
(1, 1, 'Credit Card', '1234', 'TXN-1001', 'Completed', 16.97, '2026-12-01 12:35:00'),
(2, 2, 'Debit Card', '5678', 'TXN-1002', 'Completed', 16.18, '2026-12-01 13:20:00'),
(3, 3, 'Cash', NULL, 'TXN-1003', 'Pending', 14.52, '2026-12-02 11:50:00'),
(4, 4, 'Credit Card', '9012', 'TXN-1004', 'Pending', 15.48, '2026-12-02 12:05:00'),
(5, 5, 'Debit Card', '3456', 'TXN-1005', 'Completed', 16.98, '2026-12-02 12:25:00'),
(6, 6, 'Credit Card', '6789', 'TXN-1006', 'Completed', 21.13, '2026-12-03 11:35:00'),
(7, 7, 'Cash', NULL, 'TXN-1007', 'Pending', 17.48, '2026-12-03 12:20:00'),
(8, 8, 'Debit Card', '2345', 'TXN-1008', 'Completed', 19.11, '2026-12-03 13:05:00'),
(9, 9, 'Credit Card', '4567', 'TXN-1009', 'Pending', 18.48, '2026-12-04 11:05:00'),
(10, 10, 'Debit Card', '7890', 'TXN-1010', 'Completed', 19.46, '2026-12-04 12:35:00'),
(11, 11, 'Credit Card', '1234', 'TXN-1011', 'Completed', 14.48, '2026-12-04 13:05:00'),
(12, 12, 'Cash', NULL, 'TXN-1012', 'Pending', 23.38, '2026-12-04 13:35:00'),
(13, 13, 'Debit Card', '5678', 'TXN-1013', 'Completed', 16.48, '2026-12-04 14:05:00'),
(14, 14, 'Credit Card', '9012', 'TXN-1014', 'Pending', 18.51, '2026-12-04 14:35:00'),
(15, 15, 'Debit Card', '3456', 'TXN-1015', 'Completed', 21.48, '2026-12-04 15:05:00');

INSERT INTO reviews
(review_id, customer_id, order_id, review_item_id,
 customer_name, score, review_text, review_date)
VALUES
(1, 1, 1, 1, 'James Miller', 5, 'The burger was delicious and freshly made!', '2026-12-01 14:00:00'),
(2, 2, 2, 2, 'Sarah Johnson', 4, 'The grilled cheese was good, but could have been warmer.', '2026-12-01 15:00:00'),
(3, 3, 3, 4, 'Michael Brown', 2, 'The wrap was missing some ingredients.', '2026-12-02 13:00:00'),
(4, 4, 4, 3, 'Emily Davis', 1, 'The order took too long to prepare.', '2026-12-02 14:00:00'),
(5, 5, 5, 7, 'David Wilson', 5, 'The salad was fresh and tasted great!', '2026-12-02 15:00:00'),
(6, 6, 6, 8, 'Olivia Martinez', 5, 'The bacon burger was amazing!', '2026-12-03 12:30:00'),
(7, 7, 7, 10, 'Daniel Garcia', 4, 'The chicken wrap was tasty and filling.', '2026-12-03 13:00:00'),
(8, 8, 8, 9, 'Sophia Rodriguez', 5, 'Loved the mushroom burger!', '2026-12-03 14:00:00'),
(9, 9, 9, 12, 'Matthew Anderson', 3, 'The salad was okay but needed more dressing.', '2026-12-04 12:00:00'),
(10, 10, 10, 13, 'Isabella Thomas', 5, 'The pancakes were delicious!', '2026-12-04 13:30:00'),
(11, 1, 11, 14, 'James Miller', 4, 'The bacon sandwich was very good.', '2026-12-04 14:00:00'),
(12, 2, 12, 8, 'Sarah Johnson', 5, 'The burger was fresh and flavorful.', '2026-12-04 14:30:00'),
(13, 3, 13, 7, 'Michael Brown', 4, 'Fresh salad and excellent service.', '2026-12-04 15:00:00'),
(14, 4, 14, 10, 'Emily Davis', 2, 'The wrap was cold when it arrived.', '2026-12-04 15:30:00'),
(15, 5, 15, 9, 'David Wilson', 5, 'One of the best burgers I have had!', '2026-12-04 16:00:00');