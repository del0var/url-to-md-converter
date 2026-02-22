"""
URL to Markdown Converter
Веб-приложение для конвертации веб-страниц в формат Markdown
"""

from flask import Flask, render_template, request, jsonify
import requests
from bs4 import BeautifulSoup
import html2text
import re

app = Flask(__name__)


def clean_html(html_content: str, base_url: str = "") -> str:
    """
    Очистка HTML контента от скриптов, стилей и других ненужных элементов.
    
    Args:
        html_content: Исходный HTML код страницы
        base_url: Базовый URL для преобразования относительных ссылок
        
    Returns:
        Очищенный HTML код
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Удаляем ненужные теги
    for tag in soup(['script', 'style', 'nav', 'footer', 'header', 'aside', 
                     'iframe', 'noscript', 'svg', 'form']):
        tag.decompose()
    
    # Удаляем элементы с типичными классами для навигации, рекламы и т.д.
    for class_name in ['nav', 'navigation', 'menu', 'sidebar', 'footer', 
                        'header', 'advertisement', 'ad-', 'social', 'share',
                        'comment', 'comments', 'related', 'recommendation']:
        for element in soup.find_all(class_=re.compile(class_name, re.I)):
            element.decompose()
    
    # Удаляем элементы с id для навигации и т.д.
    for id_name in ['nav', 'navigation', 'menu', 'sidebar', 'footer', 'header',
                    'comments', 'related']:
        for element in soup.find_all(id=re.compile(id_name, re.I)):
            element.decompose()
    
    # Преобразуем относительные ссылки в абсолютные
    if base_url:
        for a_tag in soup.find_all('a', href=True):
            href = a_tag['href']
            if href.startswith('/'):
                a_tag['href'] = base_url.rstrip('/') + href
            elif not href.startswith(('http://', 'https://', '#', 'mailto:')):
                a_tag['href'] = base_url.rstrip('/') + '/' + href
        
        for img_tag in soup.find_all('img', src=True):
            src = img_tag['src']
            if src.startswith('/'):
                img_tag['src'] = base_url.rstrip('/') + src
            elif not src.startswith(('http://', 'https://', 'data:')):
                img_tag['src'] = base_url.rstrip('/') + '/' + src
    
    return str(soup)


def html_to_markdown(html_content: str, base_url: str = "") -> str:
    """
    Конвертация HTML в Markdown.
    
    Args:
        html_content: HTML код для конвертации
        base_url: Базовый URL для преобразования ссылок
        
    Returns:
        Строка в формате Markdown
    """
    # Очищаем HTML
    cleaned_html = clean_html(html_content, base_url)
    
    # Настраиваем конвертер html2text
    h = html2text.HTML2Text()
    h.ignore_links = False
    h.ignore_images = False
    h.ignore_emphasis = False
    h.body_width = 0  # Отключаем перенос строк
    h.unicode_snob = True
    h.skip_internal_links = False
    h.inline_links = True
    h.protect_links = True
    h.wrap_links = False
    
    # Конвертируем в Markdown
    markdown = h.handle(cleaned_html)
    
    # Убираем лишние пустые строки
    markdown = re.sub(r'\n{3,}', '\n\n', markdown)
    
    return markdown.strip()


def fetch_url(url: str) -> tuple[str, str, bool]:
    """
    Получение содержимого веб-страницы по URL.
    
    Args:
        url: URL страницы для получения
        
    Returns:
        Кортеж (html_content, error_message, success)
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                      '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        
        # Определяем кодировку
        if response.encoding is None:
            response.encoding = 'utf-8'
            
        return response.text, "", True
        
    except requests.exceptions.Timeout:
        return "", "Превышено время ожидания ответа от сервера", False
    except requests.exceptions.ConnectionError:
        return "", "Ошибка соединения. Проверьте URL и подключение к интернету", False
    except requests.exceptions.HTTPError as e:
        return "", f"HTTP ошибка: {e.response.status_code}", False
    except requests.exceptions.RequestException as e:
        return "", f"Ошибка при запросе: {str(e)}", False


def get_base_url(url: str) -> str:
    """
    Получение базового URL из полного URL.
    
    Args:
        url: Полный URL
        
    Returns:
        Базовый URL (протокол + домен)
    """
    from urllib.parse import urlparse
    parsed = urlparse(url)
    return f"{parsed.scheme}://{parsed.netloc}"


@app.route('/')
def index():
    """Главная страница приложения."""
    return render_template('index.html')


@app.route('/convert', methods=['POST'])
def convert():
    """API эндпоинт для конвертации URL в Markdown."""
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({
            'success': False,
            'error': 'URL не указан'
        }), 400
    
    url = data['url'].strip()
    
    if not url:
        return jsonify({
            'success': False,
            'error': 'URL не может быть пустым'
        }), 400
    
    # Добавляем протокол если отсутствует
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    # Получаем содержимое страницы
    html_content, error, success = fetch_url(url)
    
    if not success:
        return jsonify({
            'success': False,
            'error': error
        }), 400
    
    # Получаем базовый URL для преобразования ссылок
    base_url = get_base_url(url)
    
    # Конвертируем в Markdown
    try:
        markdown = html_to_markdown(html_content, base_url)
        return jsonify({
            'success': True,
            'markdown': markdown,
            'url': url
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Ошибка при конвертации: {str(e)}'
        }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
