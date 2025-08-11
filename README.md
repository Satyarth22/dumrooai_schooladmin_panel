# 🎓 School Admin Panel - AI-Powered Student Data Query System

A complete AI-powered school administration panel that allows administrators to query student data using natural language with role-based access control. Built with Python, Streamlit, LangChain, and OpenAI.

## ✨ Features

- **Natural Language Queries**: Ask questions about student data in plain English
- **Role-Based Access Control**: Admins can only see data for their assigned class and region
- **AI-Powered Processing**: Uses OpenAI GPT-3.5-turbo for intelligent query interpretation
- **Fallback System**: Rule-based parsing when AI is unavailable
- **Conversation Memory**: Remembers context for follow-up questions
- **Interactive UI**: Modern Streamlit interface with real-time data visualization
- **Data Export**: Download query results as CSV files
- **Real-time Statistics**: Live metrics and analytics

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- OpenAI API key (optional, for AI features)

### Installation

1. **Clone or download the project files**
   ```bash
   # If you have the zip file, extract it to a folder
   # All files should be in the same directory
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up OpenAI API (Optional)**
   ```bash
   # Set your OpenAI API key as an environment variable
   export OPENAI_API_KEY="your-api-key-here"
   
   # On Windows:
   set OPENAI_API_KEY=your-api-key-here
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   - Navigate to: `http://localhost:8501`
   - The application will open automatically

## 📊 Data Schema

The system works with student data containing the following fields:

| Field | Type | Description |
|-------|------|-------------|
| `student_name` | String | Full name of the student |
| `class` | String | Grade level (e.g., "Grade 8", "Grade 9") |
| `submission_status` | String | "Submitted" or "Not Submitted" |
| `quiz_score` | Integer | Score from 0-100 |
| `quiz_date` | Date | Date of the quiz (YYYY-MM-DD) |
| `region` | String | Geographic region (e.g., "Northeast", "Southwest") |

## 🎯 How to Use

### 1. Admin Login
- Select your assigned class from the dropdown in the sidebar
- Select your assigned region from the dropdown in the sidebar
- The system will automatically filter data based on your role

### 2. Natural Language Queries
Type questions in plain English, such as:
- "Which students haven't submitted their homework yet?"
- "Show me performance data for Grade 8 from last week"
- "List all upcoming quizzes scheduled for next week"
- "Show me high-performing students (90+ score)"
- "Which students are from the Northeast region?"

### 3. Example Queries
The system includes pre-built example queries that you can click to try:
- Submission status queries
- Grade-specific queries
- Performance-based queries
- Regional queries
- Date-based queries

### 4. Results and Export
- View results in an interactive table
- See real-time metrics and statistics
- Download results as CSV files
- Clear results or AI memory as needed

## 🏗️ Project Structure

```
school_admin_panel/
├── app.py                 # Main Streamlit application
├── data_loader.py         # Data loading and management
├── role_filter.py         # Role-based access control
├── query_parser.py        # Natural language query processing
├── students.csv           # Sample student dataset
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── simple_test.py        # Basic setup verification
```

## 🔧 Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key for AI-powered query processing
- If not set, the system will use rule-based parsing as a fallback

### Customization

- **Data Source**: Replace `students.csv` with your own dataset
- **Roles**: Modify `role_filter.py` to implement different access control logic
- **Queries**: Extend `query_parser.py` to support additional query types
- **UI**: Customize the Streamlit interface in `app.py`

## 🤖 AI Features

### OpenAI Integration
- Uses GPT-3.5-turbo-instruct for natural language understanding
- Converts plain English queries to Pandas filtering operations
- Maintains conversation context for follow-up questions

### Fallback System
- Rule-based parsing when OpenAI API is unavailable
- Supports common query patterns and keywords
- Ensures system reliability

### Conversation Memory
- Remembers previous queries and context
- Enables follow-up questions like "Show me more details about these students"
- Can be cleared manually if needed

## 🔒 Security Features

### Role-Based Access Control
- Admins can only access data for their assigned class and region
- Automatic filtering based on admin role
- No access to unauthorized data

### Data Validation
- Input validation for all user queries
- Safe execution of generated Pandas code
- Error handling for malformed queries

## 📈 Sample Data

The included `students.csv` contains 20 sample records with:
- 5 different grade levels (Grade 8-12)
- 5 different regions (Northeast, Southwest, Northwest, Southeast, Central)
- Varied submission statuses and quiz scores
- Date range from January 15-19, 2024

## 🛠️ Troubleshooting

### Common Issues

1. **"No module named 'streamlit'"**
   ```bash
   pip install streamlit
   ```

2. **"OpenAI API key not found"**
   - Set the `OPENAI_API_KEY` environment variable
   - Or use the system without AI features (rule-based parsing will be used)

3. **"students.csv not found"**
   - Ensure all files are in the same directory
   - The system will create sample data if the file is missing

4. **"Port 8501 already in use"**
   ```bash
   streamlit run app.py --server.port 8502
   ```

### Testing Setup

Run the test script to verify your setup:
```bash
python simple_test.py
```

## 🔮 Future Enhancements

- **Database Integration**: Connect to real databases (MySQL, PostgreSQL)
- **Authentication**: Implement proper user authentication
- **Advanced Analytics**: Add charts, graphs, and trend analysis
- **Multi-language Support**: Support for different languages
- **API Endpoints**: RESTful API for external integrations
- **Real-time Updates**: Live data synchronization
- **Mobile Support**: Responsive design for mobile devices

## 📝 License

This is a prototype/demo project. Feel free to modify and extend for your own use.

## 🤝 Contributing

This is a demonstration project. For production use, consider:
- Adding proper error handling
- Implementing security best practices
- Adding comprehensive testing
- Optimizing for performance
- Adding logging and monitoring

## 📞 Support

For questions or issues:
1. Check the troubleshooting section above
2. Verify your Python version (3.10+)
3. Ensure all dependencies are installed
4. Check that all files are in the same directory

---

**Note**: This is a prototype system designed for demonstration purposes. For production use, implement proper security measures, error handling, and data validation.
