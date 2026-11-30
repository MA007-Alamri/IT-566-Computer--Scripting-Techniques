#!/bin/bash
# Prepare the family expenses database

mkdir -p logs

d=$(date)
echo $d

# Drop the old database if it exists
echo "Removing the family expenses database..."
/c/MAMP/bin/mysql/bin/mysql.exe -u root -p -P 3306 < expenses_db_v1/drop_family_expenses_db.sql 2>&1 | tee -a logs/drop_database.log

# Create the database and tables
echo "Creating family expenses database..."
/c/MAMP/bin/mysql/bin/mysql.exe -u root -p -P 3306 < expenses_db_v1/create_family_expenses_db.sql 2>&1 | tee -a logs/create_database.log

# Insert the family expenses test data
echo "Adding family expenses test data..."
/c/MAMP/bin/mysql/bin/mysql.exe -u root -p -P 3306 < expenses_db_v1/insert_family_expenses_test_data.sql 2>&1 | tee -a logs/insert_data.log
