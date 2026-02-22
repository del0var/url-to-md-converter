# URL to Markdown Converter

[English](#english) | [Русский](#русский)

---

<a name="english"></a>
## English

A web application for converting web pages to Markdown format.

### Description

URL to Markdown Converter is a simple and convenient web application that allows you to convert the content of any web pages to Markdown format. The application automatically cleans HTML from navigation elements, ads, scripts, and styles, leaving only the main content.

### Features

- 🔄 Convert any web page to Markdown
- 🧹 Automatic cleaning from navigation, ads, and unnecessary elements
- 🔗 Converting relative links to absolute
- 📋 Copy result to clipboard with one click
- 💾 Download result as .md file
- 📱 Responsive design for mobile devices

### Technologies

- **Backend:** Python, Flask
- **Parsing:** BeautifulSoup4
- **Conversion:** html2text
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)

### Installation

#### Clone the repository

```bash
git clone <repository-url>
cd URLToMD
```

#### Create virtual environment

```bash
python -m venv .venv
```

#### Activation on Windows:
```bash
.venv\Scripts\activate
```

#### Activation on Linux/macOS:
```bash
source .venv/bin/activate
```

#### Install dependencies

```bash
pip install -r requirements.txt
```

### Running

```bash
python main.py
```

The application will be available at: `http://localhost:5000`

### Running with Docker

#### Build the image

```bash
docker build -t url-to-md .
```

#### Run the container

```bash
docker run -p 5000:5000 url-to-md
```

The application will be available at: `http://localhost:5000`

#### Run with Docker Compose

```bash
docker-compose up -d
```

### Usage

1. Open the application in your browser
2. Enter the URL of the web page in the input field
3. Click the "Convert" button
4. The resulting Markdown can be:
   - Copied to clipboard (button "📋 Copy")
   - Downloaded as .md file (button "💾 Download")

### API

#### POST /convert

Converts a web page to Markdown.

**Request:**
```json
{
  "url": "https://example.com"
}
```

**Success response:**
```json
{
  "success": true,
  "markdown": "# Title\n\nPage content...",
  "url": "https://example.com"
}
```

**Error response:**
```json
{
  "success": false,
  "error": "Error description"
}
```

### Project Structure

```
URLToMD/
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker image configuration
├── docker-compose.yml   # Docker Compose configuration
├── README.md            # Documentation
├── templates/
│   └── index.html       # Main page
└── .venv/               # Virtual environment
```

### Dependencies

- Flask >= 2.3.0
- requests >= 2.31.0
- beautifulsoup4 >= 4.12.0
- html2text >= 2020.1.16

### License

MIT License

---

<a name="русский"></a>
## Русский

Веб-приложение для конвертации веб-страниц в формат Markdown.

### Описание

URL to Markdown Converter — это простое и удобное веб-приложение, которое позволяет преобразовывать содержимое любых веб-страниц в формат Markdown. Приложение автоматически очищает HTML от навигационных элементов, рекламы, скриптов и стилей, оставляя только основной контент.

### Возможности

- 🔄 Конвертация любой веб-страницы в Markdown
- 🧹 Автоматическая очистка от навигации, рекламы и лишних элементов
- 🔗 Преобразование относительных ссылок в абсолютные
- 📋 Копирование результата в буфер обмена одним кликом
- 💾 Скачивание результата в .md файл
- 📱 Адаптивный дизайн для мобильных устройств

### Технологии

- **Backend:** Python, Flask
- **Парсинг:** BeautifulSoup4
- **Конвертация:** html2text
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)

### Установка

#### Клонирование репозитория

```bash
git clone <url-репозитория>
cd URLToMD
```

#### Создание виртуального окружения

```bash
python -m venv .venv
```

#### Активация на Windows:
```bash
.venv\Scripts\activate
```

#### Активация на Linux/macOS:
```bash
source .venv/bin/activate
```

#### Установка зависимостей

```bash
pip install -r requirements.txt
```

### Запуск

```bash
python main.py
```

Приложение будет доступно по адресу: `http://localhost:5000`

### Запуск через Docker

#### Сборка образа

```bash
docker build -t url-to-md .
```

#### Запуск контейнера

```bash
docker run -p 5000:5000 url-to-md
```

Приложение будет доступно по адресу: `http://localhost:5000`

#### Запуск через Docker Compose

```bash
docker-compose up -d
```

### Использование

1. Откройте приложение в браузере
2. Введите URL веб-страницы в поле ввода
3. Нажмите кнопку "Конвертировать"
4. Полученный Markdown можно:
   - Скопировать в буфер обмена (кнопка "📋 Копировать")
   - Скачать как файл .md (кнопка "💾 Скачать")

### API

#### POST /convert

Конвертирует веб-страницу в Markdown.

**Запрос:**
```json
{
  "url": "https://example.com"
}
```

**Успешный ответ:**
```json
{
  "success": true,
  "markdown": "# Заголовок\n\nСодержимое страницы...",
  "url": "https://example.com"
}
```

**Ответ с ошибкой:**
```json
{
  "success": false,
  "error": "Описание ошибки"
}
```

### Структура проекта

```
URLToMD/
├── main.py              # Основной файл приложения
├── requirements.txt     # Зависимости Python
├── Dockerfile           # Конфигурация Docker образа
├── docker-compose.yml   # Конфигурация Docker Compose
├── README.md            # Документация
├── templates/
│   └── index.html       # Главная страница
└── .venv/               # Виртуальное окружение
```

### Зависимости

- Flask >= 2.3.0
- requests >= 2.31.0
- beautifulsoup4 >= 4.12.0
- html2text >= 2020.1.16

### Лицензия

MIT License
