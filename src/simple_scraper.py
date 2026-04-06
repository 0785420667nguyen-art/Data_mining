"""
Web scraper đơn giản - KHÔNG CẦN API KEY
Crawl review từ các trang web công khai
"""
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import pandas as pd
import time
import os

def scrape_imdb_reviews(movie_id='tt0111161', max_reviews=50):
    """
    Scrape reviews từ IMDB (không cần API key)
    
    Args:
        movie_id: IMDB movie ID (ví dụ: tt0111161 = The Shawshank Redemption)
        max_reviews: Số review tối đa
    """
    print(f"\n{'='*60}")
    print(f"SCRAPING IMDB REVIEWS - Movie ID: {movie_id}")
    print(f"{'='*60}\n")
    
    reviews = []
    url = f"https://www.imdb.com/title/{movie_id}/reviews"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        print(f"Đang truy cập: {url}")
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            review_containers = soup.find_all('div', class_='review-container')
            
            for container in review_containers[:max_reviews]:
                try:
                    # Lấy text review
                    content = container.find('div', class_='text')
                    if content:
                        text = content.get_text(strip=True)
                        
                        # Lấy rating nếu có
                        rating_elem = container.find('span', class_='rating-other-user-rating')
                        rating = None
                        if rating_elem:
                            rating_span = rating_elem.find('span')
                            if rating_span:
                                rating = rating_span.get_text(strip=True)
                        
                        # Lấy title
                        title_elem = container.find('a', class_='title')
                        title = title_elem.get_text(strip=True) if title_elem else ''
                        
                        reviews.append({
                            'text': text,
                            'title': title,
                            'rating': rating,
                            'movie_id': movie_id,
                            'language': 'en',
                            'source': 'IMDB'
                        })
                except Exception:
                    continue
            
            print(f"✓ Đã scrape {len(reviews)} reviews")
            return reviews
        else:
            print(f"✗ Lỗi: HTTP {response.status_code}")
            return []
            
    except Exception as e:
        print(f"✗ Lỗi khi scrape: {e}")
        return []

def scrape_multiple_movies():
    """
    Scrape reviews từ nhiều phim phổ biến
    """
    print("\n" + "="*60)
    print("SCRAPING REVIEWS TỪ NHIỀU PHIM")
    print("="*60 + "\n")
    
    # Danh sách phim phổ biến (IMDB IDs)
    popular_movies = {
        'tt0111161': 'The Shawshank Redemption',
        'tt0068646': 'The Godfather',
        'tt0468569': 'The Dark Knight',
        'tt0108052': 'Schindler\'s List',
        'tt0167260': 'The Lord of the Rings',
    }
    
    all_reviews = []
    
    for movie_id, movie_title in popular_movies.items():
        print(f"\n[{len(all_reviews)+1}/{len(popular_movies)}] Scraping: {movie_title}")
        reviews = scrape_imdb_reviews(movie_id, max_reviews=20)
        
        # Thêm tên phim
        for review in reviews:
            review['movie_title'] = movie_title
        
        all_reviews.extend(reviews)
        time.sleep(2)  # Delay để tránh bị block
    
    return all_reviews

def save_scraped_data(reviews, filename=None):
    """
    Lưu dữ liệu đã scrape
    """
    os.makedirs('data/raw', exist_ok=True)
    
    if not reviews:
        print("Không có dữ liệu để lưu!")
        return
    
    df = pd.DataFrame(reviews)
    
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'scraped_reviews_{timestamp}.csv'
    
    filepath = f'data/raw/{filename}'
    df.to_csv(filepath, index=False, encoding='utf-8-sig')
    
    print(f"\n{'='*60}")
    print("THỐNG KÊ DỮ LIỆU")
    print(f"{'='*60}")
    print(f"Tổng số reviews: {len(df)}")
    if 'movie_title' in df.columns:
        print(f"\nPhân bố theo phim:")
        print(df['movie_title'].value_counts())
    
    print(f"\n✓ Đã lưu vào: {filepath}")

def main():
    """
    Chạy scraper
    """
    print("\n" + "="*60)
    print("WEB SCRAPER - KHÔNG CẦN API KEY")
    print("="*60)
    
    os.makedirs('data/raw', exist_ok=True)
    
    print("\nLưu ý:")
    print("- Web scraping có thể bị chặn nếu request quá nhiều")
    print("- Chỉ nên dùng cho mục đích học tập")
    print("- Tốc độ chậm hơn API chính thức")
    
    print("\nBắt đầu scraping...")
    reviews = scrape_multiple_movies()
    
    if reviews:
        save_scraped_data(reviews, 'imdb_scraped_reviews.csv')
        print("\n✓ Hoàn thành!")
    else:
        print("\n✗ Không scrape được dữ liệu")
        print("Gợi ý: Thử lại sau hoặc dùng nguồn dữ liệu khác như OpenML.")
        
if __name__ == '__main__':
    main()
