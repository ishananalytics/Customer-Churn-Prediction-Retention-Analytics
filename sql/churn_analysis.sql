-- Customer Churn Prediction & Retention Analytics

-- 1. Total Customers
SELECT COUNT(*) AS total_customers
FROM cleaned_churn_data;

-- 2. Churned Customers
SELECT COUNT(*) AS churned_customers
FROM cleaned_churn_data
WHERE Churn = 'Yes';

-- 3. Churn Rate
SELECT 
ROUND(
SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
) AS churn_rate
FROM cleaned_churn_data;

-- 4. Revenue Lost Due To Churn
SELECT 
ROUND(SUM(MonthlyCharges), 2) AS revenue_lost
FROM cleaned_churn_data
WHERE Churn = 'Yes';

-- 5. Churn by Contract
SELECT 
Contract,
COUNT(*) AS churned_customers
FROM cleaned_churn_data
WHERE Churn = 'Yes'
GROUP BY Contract
ORDER BY churned_customers DESC;

-- 6. Churn by Payment Method
SELECT 
PaymentMethod,
COUNT(*) AS churned_customers
FROM cleaned_churn_data
WHERE Churn = 'Yes'
GROUP BY PaymentMethod
ORDER BY churned_customers DESC;

-- 7. Risk Level Count
SELECT 
Risk_Level,
COUNT(*) AS customer_count
FROM cleaned_churn_data
GROUP BY Risk_Level
ORDER BY customer_count DESC;