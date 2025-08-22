import json
import os
from openai import OpenAI
import streamlit as st
from typing import Dict, List, Any

class AIAnalyst:
    """
    AI-powered financial document analyst using OpenAI GPT-4o
    """
    
    def __init__(self):
        # the newest OpenAI model is "gpt-4o" which was released May 13, 2024.
        # do not change this unless explicitly requested by the user
        self.model = "gpt-4o"
        self.api_key = os.getenv("OPENAI_API_KEY", "your-openai-api-key")
        
        try:
            self.client = OpenAI(api_key=self.api_key)
        except Exception as e:
            st.error(f"Failed to initialize OpenAI client: {str(e)}")
            self.client = None
    
    def generate_executive_briefing(self, document_content: str, document_names: List[str]) -> Dict[str, Any]:
        """
        Generate comprehensive executive briefing from financial documents
        
        Args:
            document_content: Combined text content from all documents
            document_names: List of document filenames
            
        Returns:
            Dict containing structured analysis results
        """
        if not self.client:
            raise Exception("OpenAI client not initialized. Check your API key.")
        
        try:
            # Create structured prompt for executive briefing
            prompt = self._create_briefing_prompt(document_content, document_names)
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self._get_system_prompt()
                    },
                    {
                        "role": "user", 
                        "content": prompt
                    }
                ],
                response_format={"type": "json_object"},
                temperature=0.3,  # Lower temperature for more consistent analysis
                max_tokens=4000
            )
            
            # Parse the JSON response
            analysis_result = json.loads(response.choices[0].message.content)
            
            # Validate and enhance the results
            return self._validate_and_enhance_analysis(analysis_result)
            
        except json.JSONDecodeError as e:
            st.error(f"Failed to parse AI response as JSON: {str(e)}")
            raise Exception("AI response was not in valid JSON format")
        except Exception as e:
            st.error(f"AI analysis failed: {str(e)}")
            raise Exception(f"Failed to generate executive briefing: {str(e)}")
    
    def _get_system_prompt(self) -> str:
        """
        Get the system prompt that defines the AI analyst's role
        """
        return """You are a senior financial analyst and strategic advisor with expertise in:
        - Corporate finance and investment analysis  
        - Risk assessment and management
        - Competitive intelligence and market analysis
        - Strategic planning and business development
        - Executive reporting and communication

        Your task is to analyze financial documents and generate executive-level briefings that provide actionable insights for C-suite decision makers. Focus on identifying material risks, strategic opportunities, competitive threats, and providing clear recommendations with business rationale.

        Always respond in valid JSON format with the structure requested by the user."""
    
    def _create_briefing_prompt(self, content: str, document_names: List[str]) -> str:
        """
        Create structured prompt for generating executive briefing
        """
        docs_list = ", ".join(document_names)
        
        return f"""
        Analyze the following financial documents and generate a comprehensive executive briefing:

        DOCUMENTS ANALYZED: {docs_list}

        DOCUMENT CONTENT:
        {content}

        Please provide your analysis in the following JSON structure:

        {{
            "executive_summary": "2-3 sentence high-level summary of key findings and implications",
            "risks": [
                {{
                    "title": "Brief risk title",
                    "severity": "High/Medium/Low",
                    "description": "Detailed risk description",
                    "impact": "Potential business impact",
                    "mitigation": "Recommended mitigation strategies"
                }}
            ],
            "opportunities": [
                {{
                    "title": "Brief opportunity title", 
                    "priority": "High/Medium/Low",
                    "description": "Detailed opportunity description",
                    "impact": "Potential business impact",
                    "action_items": "Recommended next steps"
                }}
            ],
            "recommendations": [
                {{
                    "title": "Recommendation title",
                    "priority": "High/Medium/Low", 
                    "timeframe": "Immediate/Short-term/Long-term",
                    "description": "Detailed recommendation with rationale",
                    "expected_outcome": "Expected business outcome"
                }}
            ],
            "competitors": [
                {{
                    "name": "Competitor name",
                    "strength": "Key competitive advantage",
                    "weakness": "Key vulnerability", 
                    "market_position": "Market positioning assessment",
                    "threat_level": "High/Medium/Low"
                }}
            ],
            "market_positioning": "Overall assessment of company's market position, trends, and strategic implications"
        }}

        ANALYSIS GUIDELINES:
        - Focus on material, actionable insights that impact business performance
        - Identify both quantitative metrics and qualitative factors
        - Consider industry context and competitive landscape
        - Prioritize findings by business impact and urgency
        - Provide specific, actionable recommendations
        - Flag any regulatory, operational, or financial red flags
        - Look for emerging trends and market shifts
        - Assess management commentary and strategic direction
        """
    
    def _validate_and_enhance_analysis(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate and enhance the analysis results
        """
        # Ensure required fields exist
        required_fields = ['executive_summary', 'risks', 'opportunities', 'recommendations', 'competitors', 'market_positioning']
        
        for field in required_fields:
            if field not in analysis:
                analysis[field] = [] if field != 'executive_summary' and field != 'market_positioning' else ""
        
        # Validate risk severity levels
        valid_severities = ['High', 'Medium', 'Low']
        for risk in analysis.get('risks', []):
            if risk.get('severity') not in valid_severities:
                risk['severity'] = 'Medium'
        
        # Validate opportunity priorities  
        valid_priorities = ['High', 'Medium', 'Low']
        for opp in analysis.get('opportunities', []):
            if opp.get('priority') not in valid_priorities:
                opp['priority'] = 'Medium'
        
        # Validate recommendation timeframes
        valid_timeframes = ['Immediate', 'Short-term', 'Long-term']
        for rec in analysis.get('recommendations', []):
            if rec.get('timeframe') not in valid_timeframes:
                rec['timeframe'] = 'Short-term'
        
        # Validate competitor threat levels
        valid_threats = ['High', 'Medium', 'Low']
        for comp in analysis.get('competitors', []):
            if comp.get('threat_level') not in valid_threats:
                comp['threat_level'] = 'Medium'
        
        return analysis
    
    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """
        Analyze sentiment of financial text
        """
        if not self.client:
            raise Exception("OpenAI client not initialized")
            
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a financial sentiment analyst. Analyze the sentiment of financial text and provide a sentiment score from -1 (very negative) to 1 (very positive), along with confidence and key sentiment drivers. Respond in JSON format."
                    },
                    {
                        "role": "user",
                        "content": f"Analyze the financial sentiment of this text: {text[:2000]}"  # Limit text length
                    }
                ],
                response_format={"type": "json_object"},
                temperature=0.3
            )
            
            return json.loads(response.choices[0].message.content)
            
        except Exception as e:
            raise Exception(f"Sentiment analysis failed: {str(e)}")
    
    def extract_key_metrics(self, text: str) -> Dict[str, Any]:
        """
        Extract key financial metrics and KPIs from text
        """
        if not self.client:
            raise Exception("OpenAI client not initialized")
            
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system", 
                        "content": "You are a financial data extraction expert. Extract key financial metrics, KPIs, and quantitative data from financial documents. Return structured JSON with metrics, values, units, and time periods where available."
                    },
                    {
                        "role": "user",
                        "content": f"Extract key financial metrics from this text: {text[:2000]}"
                    }
                ],
                response_format={"type": "json_object"},
                temperature=0.1  # Very low temperature for data extraction
            )
            
            return json.loads(response.choices[0].message.content)
            
        except Exception as e:
            raise Exception(f"Metric extraction failed: {str(e)}")
