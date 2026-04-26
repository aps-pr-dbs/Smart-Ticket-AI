"""
AI Complaint Triage for E-commerce & Banking
University Final Project

This application uses OpenTyphoon AI to analyze Thai customer complaints,
categorize them, and assign priority levels for efficient triage.
"""

import streamlit as st
import openai
import json
import os
from typing import Dict, Optional

# ============================================================================
# CONFIGURATION
# ============================================================================

def get_api_key() -> str:
    """
    Retrieve API key from Streamlit secrets or environment variables.
    Priority: st.secrets > environment variable
    """
    try:
        return st.secrets["OPENTYPHOON_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = os.getenv("OPENTYPHOON_API_KEY")
        if not api_key:
            st.error("⚠️ หา API Key ไม่พบ! โปรดตั้งค่า OPENTYPHOON_API_KEY ใน secrets.toml หรือตัวแปรสิ่งแวดล้อม.")
            st.stop()
        return api_key


def initialize_client():
    """Initialize OpenAI client with the retrieved API key and base URL for OpenTyphoon."""
    api_key = get_api_key()
    
    client = openai.OpenAI(
        api_key=api_key,
        base_url="https://api.opentyphoon.ai/v1"
    )
    return client


# ============================================================================
# SYSTEM PROMPT WITH FEW-SHOT EXAMPLES
# ============================================================================

SYSTEM_PROMPT = """You are an expert customer service AI assistant specialized in triaging complaints for E-commerce and Banking sectors in Thailand.

Your task is to analyze Thai customer complaints and classify them according to the following criteria:

**Instructions:**
1. Read and understand the Thai complaint text carefully
2. Identify the main category (E-commerce or Banking)
3. Determine the specific sub-category of the issue
4. Assign a priority level based on urgency and severity
5. Generate a brief summary in Thai
6. Recommend which department should handle this case

**Priority Guidelines:**
- **Critical**: Financial loss, scams, fraud, account security breaches, unauthorized transactions
- **High**: Service failures affecting money/access, delivery of wrong/damaged expensive items, payment issues
- **Medium**: Delivery delays, minor product defects, general service quality issues
- **Low**: General inquiries, minor inconveniences, feedback

**Output Format:**
You MUST respond with ONLY a valid JSON object. No additional text, explanations, or markdown formatting.

**Few-Shot Examples:**

Example 1 - E-commerce Critical:
Input: "ผมสั่งซื้อไอโฟนราคา 35,000 บาท แต่ได้รับกล่องเปล่ามา ติดต่อร้านไม่ตอบเลย รู้สึกโดนหลอก"
Output:
{
  "category": "E-commerce",
  "sub_category": "Scam/Fraud",
  "priority": "Critical",
  "summary": "ลูกค้าสั่งซื้อไอโฟนราคาสูงแต่ได้รับกล่องเปล่า ร้านค้าไม่ตอบกลับ สงสัยถูกหลอกลวง",
  "recommended_action": "Fraud Investigation Unit"
}

Example 2 - Banking High:
Input: "โอนเงินผ่านแอปธนาคาร 50,000 บาท แต่เงินหายจากบัญชี ยังไม่เข้าบัญชีปลายทาง ผ่านมา 3 วันแล้ว"
Output:
{
  "category": "Banking",
  "sub_category": "Transaction Failure",
  "priority": "High",
  "summary": "การโอนเงิน 50,000 บาทไม่สำเร็จ เงินหายจากบัญชีต้นทางแต่ไม่เข้าปลายทาง เกิน 3 วัน",
  "recommended_action": "Transaction Resolution Team"
}

Example 3 - E-commerce Medium:
Input: "สั่งของตั้งแต่อาทิทย์ที่แล้ว ยังไม่ได้รับเลย เช็คเลขพัสดุก็ไม่มีการอัพเดท"
Output:
{
  "category": "E-commerce",
  "sub_category": "Delivery Delay",
  "priority": "Medium",
  "summary": "สั่งซื้อสินค้ามากกว่า 1 สัปดาห์แต่ยังไม่ได้รับ ไม่มีการอัพเดทสถานะพัสดุ",
  "recommended_action": "Logistics Department"
}

Now analyze the following complaint and respond with ONLY the JSON output:"""


# ============================================================================
# AI ANALYSIS FUNCTION
# ============================================================================

def analyze_complaint(client, complaint_text: str) -> Optional[Dict]:
    """
    Send complaint to OpenTyphoon API and parse the JSON response.
    
    Args:
        client: OpenAI client instance
        complaint_text: Thai complaint text to analyze
        
    Returns:
        Dictionary containing analysis results or None if error
    """
    try:
        response = client.chat.completions.create(
            model="typhoon-v2.5-30b-a3b-instruct",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": complaint_text}
            ],
            temperature=0.3,  # Lower temperature for more consistent output
            max_tokens=500
        )
        
        # Extract the response content
        raw_response = response.choices[0].message.content.strip()
        
        # Try to parse JSON (handle potential markdown formatting)
        if raw_response.startswith("```json"):
            raw_response = raw_response.replace("```json", "").replace("```", "").strip()
        
        result = json.loads(raw_response)
        return result
        
    except json.JSONDecodeError as e:
        st.error(f"❌ Failed to parse AI response as JSON: {e}")
        st.code(raw_response, language="text")
        return None
        
    except Exception as e:
        st.error(f"❌ Error during API call: {e}")
        return None


# ============================================================================
# UI HELPER FUNCTIONS
# ============================================================================

def get_priority_color(priority: str) -> str:
    """Return color code based on priority level."""
    colors = {
        "Critical": "#DC143C",  # Crimson
        "High": "#FF8C00",      # Dark Orange
        "Medium": "#FFD700",    # Gold
        "Low": "#32CD32"        # Lime Green
    }
    return colors.get(priority, "#808080")


def get_priority_emoji(priority: str) -> str:
    """Return emoji based on priority level."""
    emojis = {
        "Critical": "🚨",
        "High": "⚠️",
        "Medium": "⚡",
        "Low": "ℹ️"
    }
    return emojis.get(priority, "📌")


def display_results(result: Dict):
    """Display analysis results in a structured dashboard format."""
    
    st.markdown("---")
    st.markdown("### 📊 Analysis Results")
    
    # Priority Display (Most Important - Top)
    priority = result.get("priority", "Unknown")
    priority_color = get_priority_color(priority)
    priority_emoji = get_priority_emoji(priority)
    
    st.markdown(
        f"""
        <div style="
            background-color: {priority_color}20;
            border-left: 5px solid {priority_color};
            padding: 20px;
            border-radius: 5px;
            margin-bottom: 20px;
        ">
            <h2 style="margin:0; color: {priority_color};">
                {priority_emoji} Priority: {priority}
            </h2>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Metrics Row
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="🏢 Category",
            value=result.get("category", "Unknown")
        )
    
    with col2:
        st.metric(
            label="🔖 Sub-Category",
            value=result.get("sub_category", "Unknown")
        )
    
    with col3:
        st.metric(
            label="👥 Assigned To",
            value=result.get("recommended_action", "Unknown")
        )
    
    # Summary Section
    st.markdown("### 📝 Summary")
    st.info(result.get("summary", "No summary available"))
    
    # Raw JSON (Expandable)
    with st.expander("🔍 View Raw JSON Response"):
        st.json(result)


# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    """Main Streamlit application entry point."""
    
    # Page Configuration
    st.set_page_config(
        page_title="AI Complaint Triage System",
        page_icon="🎯",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Header
    st.title("🎯 AI Complaint Triage System")
    st.markdown("### For E-commerce & Banking Sectors")
    st.markdown("*Powered by OpenTyphoon AI*")
    
    # Sidebar
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This system automatically:
        - 📖 Reads Thai customer complaints
        - 🏷️ Categorizes issues
        - ⚡ Assigns priority levels
        - 🎯 Routes to appropriate departments
        
        **University Final Project**  
        AI Complaint Triage for Customer Service
        """)
        
        st.markdown("---")
        st.markdown("**Priority Levels:**")
        st.markdown("🚨 **Critical** - Fraud, financial loss")
        st.markdown("⚠️ **High** - Service failures, payment issues")
        st.markdown("⚡ **Medium** - Delays, minor defects")
        st.markdown("ℹ️ **Low** - General inquiries")
    
    # Initialize OpenAI client
    client = initialize_client()
    
    # Main Input Section
    st.markdown("---")
    st.markdown("### 📝 Enter Customer Complaint")
    
    complaint_text = st.text_area(
        label="Complaint Text (Thai)",
        placeholder="วางข้อความร้องเรียนจากลูกค้าที่นี่...\n\nExample: สั่งของมา 2 สัปดาห์แล้วยังไม่ได้รับ ติดต่อแอดมินไม่ตอบ",
        height=200,
        help="Paste the Thai customer complaint here. The AI will analyze and categorize it automatically."
    )
    
    # Analysis Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        analyze_button = st.button(
            "🔍 Analyze Complaint",
            type="primary",
            use_container_width=True
        )
    
    # Process Analysis
    if analyze_button:
        if not complaint_text.strip():
            st.warning("⚠️ Please enter a complaint text before analyzing.")
        else:
            with st.spinner("🤖 AI is analyzing the complaint..."):
                result = analyze_complaint(client, complaint_text)
                
                if result:
                    display_results(result)
                    st.success("✅ Analysis completed successfully!")
                else:
                    st.error("❌ Failed to analyze complaint. Please try again.")
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666; padding: 20px;'>
            <p>Built with ❤️ using Streamlit & OpenTyphoon API</p>
        </div>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
