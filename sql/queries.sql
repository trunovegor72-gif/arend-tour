-- 1. Каталог по цене
SELECT name, price_per_day FROM equipment ORDER BY price_per_day LIMIT 5 OFFSET 0;

-- 2. Снаряжение до 200 рублей
SELECT name FROM equipment WHERE price_per_day <= 200;

-- 3. Палатки на складе
SELECT name, total_count FROM equipment WHERE category = 'Палатки';

-- 4. Кто взял снаряжение
SELECT r.id, c.name, e.name, r.quantity FROM rentals r
JOIN clients c ON c.id = r.client_id JOIN equipment e ON e.id = r.equipment_id;

-- 5. Стоимость за сутки по открытым заказам
SELECT r.id, e.price_per_day * r.quantity AS daily_cost
FROM rentals r JOIN equipment e ON e.id = r.equipment_id WHERE r.is_closed = 0;

-- 6. Минимальный и средний тарифы
SELECT MIN(price_per_day), AVG(price_per_day) FROM equipment;

-- 7. Общее количество единиц
SELECT SUM(total_count) FROM equipment;

-- 8. Остатки по категориям на складе до выдачи
SELECT category, SUM(total_count) FROM equipment GROUP BY category;

-- 9. Клиенты с арендой
SELECT c.name, COUNT(r.id) FROM clients c JOIN rentals r ON r.client_id = c.id
GROUP BY c.id HAVING COUNT(r.id) > 0;

-- 10. Свободное снаряжение на 15 сентября
SELECT e.name, e.total_count - COALESCE(SUM(r.quantity), 0) AS free
FROM equipment e LEFT JOIN rentals r ON e.id = r.equipment_id
  AND r.is_closed = 0 AND r.start_date <= '2026-09-15' AND r.end_date > '2026-09-15'
GROUP BY e.id HAVING free > 0;
