## Проект для тестирования мобильного приложения pnv

Отчет тестирования собирается с помощью плагина appium-reporter-plugin, совместимый с appium 2.0
https://github.com/AppiumTestDistribution/appium-reporter-plugin?tab=readme-ov-file#appium-reporter-plugin

### Запуск приложения и настройка appium-сервера
1. В эмуляторе запустить приложение pnv.apk
2. Установить плагин appium-reporter-plugin
```bash
   appium plugin install --source=npm appium-reporter-plugin 
```
3. Запустить appium-сервер, подключив плагин
```bash
   appium --use-plugins=appium-reporter-plugin
```
4. По умолчанию Appium-сервер запускается на http://127.0.0.1:4723. Добавить адрес сервера в файл .env (см. образец .env_sample)
   (эта информация выводится в консоль при старте сервера).


### Виртуальное окружение
1. Создать окружение:  
```bash
   python3.10 -m venv venv
```
2. Активировать:  
```bash
  source venv/bin/activate
```
3. Установить зависимости:  
```bash
  pip install -r requirements.txt
```


### Запуск тестов
```bash
    pytest
```