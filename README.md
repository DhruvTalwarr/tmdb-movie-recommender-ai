# 🎬 AI Movie Recommendation System

A **content-based Movie Recommendation System** built using **Machine Learning** and **Streamlit**, featuring a **futuristic glassmorphism UI** and powered by the **TMDB 5000 Movies & Credits dataset**.

The system recommends movies based on similarity between movie metadata such as **overview, cast, and crew**, and displays posters in a modern, Netflix-inspired interface.

---

## 🚀 Live Demo
🔗 Deployed on **Vercel**  
*(Add your deployed link here)*

---

## 🧠 How It Works

This project uses **content-based filtering** to recommend movies similar to a selected one.

### Dataset Used
- `tmdb_5000_movies.csv`
- `tmdb_5000_credits.csv`

Source: **The Movie Database (TMDB)**

---

## 🔄 Data Processing Pipeline

1. **Merged datasets**
   - Combined `movies` and `credits` datasets using the `movie_id` column.

2. **Selected important features**
   - `overview`
   - `cast`
   - `crew`

3. **Feature engineering**
   - Extracted:
     - Top actors from cast
     - Director from crew
   - Converted all features into a **single text format**

4. **Tags creation**
   - Created a unified `tags` column by combining:
     ```
     overview + cast + crew
     ```

5. **Text preprocessing**
   - Lowercasing
   - Removing spaces
   - Tokenization
   - Stemming

6. **Vectorization**
   - Applied **CountVectorizer** to convert text into vectors.

7. **Similarity calculation**
   - Used **Cosine Similarity** to compute similarity between movies.

---

## 🎨 User Interface

- Built using **Streamlit**
- Styled with **custom CSS**
- Features:
  - 🌌 Dark futuristic theme
  - 🪟 Glassmorphism movie cards
  - ✨ Hover animations
  - 🎬 Poster-based recommendations
  - ⚡ Fast response with caching

---

## 🛠️ Tech Stack

- **Python**
- **Pandas & NumPy**
- **Scikit-learn**
- **NLTK**
- **Streamlit**
- **TMDB API**
- **HTML & CSS (Glassmorphism UI)**
- **Vercel (Deployment)**

---

## 📂 Project Structure

