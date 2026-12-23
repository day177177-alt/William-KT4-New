# Архитектура

    data/log.csv -> journal -> metrics -> export -> report.txt, *.svg
                       ^
                    dialog

`dialog` определяет тип команды, `journal` читает и очищает данные,
`metrics` считает показатели, `export` создаёт файлы, `main.py` связывает модули.
Команды только классифицируются, приложения не запускаются.
