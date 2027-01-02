# Write your MySQL query statement below
SELECT t1.customer_id, count(t1.visit_id) as count_no_trans
FROM Visits as t1
left join Transactions as t2
on t1.visit_id = t2.visit_id
where t2.transaction_id is null
group by t1.customer_id;