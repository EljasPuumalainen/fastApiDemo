create_table = """
    CREATE TABLE IF NOT EXISTS todos (
        todo_id SERIAL NOT NULL PRIMARY KEY,
        name VARCHAR(255),
        description VARCHAR(255)
    );
"""

insert_into = """
    INSERT INTO todos (name, description)
    VALUES
    ('Clean workspace', 'Wipe down the desk and organize cables'),
    ('Buy groceries', 'Pick up milk, bread, fruit, and coffee'),
    ('Create weekly plan', 'Write down the top priorities for Monday'),
    ('Back up projects', 'Make sure the latest changes are pushed to Git'),
    ('Go for a 30-min walk', 'Take a brisk walk or light jog outside'),
    ('Pay electricity bill', 'Check the due date and pay via online banking'),
    ('Update dependencies', 'Check package versions in a test folder'),
    ('Read a book', 'Read at least 20 pages before going to sleep'),
    ('Water houseplants', 'Check soil moisture and water if needed'),
    ('Clean up downloads folder', 'Delete old installers and duplicate files'),
    ('Prep lunch', 'Prepare meal boxes for tomorrow'),
    ('Check emails', 'Reply to important messages and archive the rest'),
    ('Stretch in the evening', 'Do a 10-minute neck and back stretch routine'),
    ('Plan the weekend', 'Confirm plans and organize schedules'),
    ('Do laundry', 'Sort clothes and run the washing machine'),
    ('Write study notes', 'Summarize the key takeaways from today'),
    ('Review calendar', 'Confirm next week''s meetings and appointments'),
    ('Drink enough water', 'Fill a water bottle in the morning and keep it nearby'),
    ('Close unused browser tabs', 'Close old tabs and bookmark anything important'),
    ('Visit the pharmacy', 'Pick up a prescription or restock first-aid supplies');
"""