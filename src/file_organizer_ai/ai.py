import json
import boto3
from typing import Dict, List
from langchain_aws import ChatBedrock
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from .config import AWS_REGION, MODEL_ID, PLANNING_PROMPT, VERIFICATION_PROMPT

class AIOrganizer:
    def __init__(self):
        self.llm = self._setup_llm()
        
    def _setup_llm(self):
        """Initialize the Bedrock LLM."""
        try:
            # Create a boto3 session to verify credentials implicitly
            boto3.Session().client('bedrock-runtime', region_name=AWS_REGION)
            
            return ChatBedrock(
                model_id=MODEL_ID,
                model_kwargs={"temperature": 0},
                region_name=AWS_REGION
            )
        except Exception as e:
            raise Exception(f"Failed to initialize AWS Bedrock: {str(e)}")

    def plan_organization(self, filenames: List[str]) -> Dict[str, str]:
        """
        Step 1: Global Planning
        Group files based on their names.
        """
        if not filenames:
            return {}
            
        prompt = ChatPromptTemplate.from_template(PLANNING_PROMPT)
        chain = prompt | self.llm | StrOutputParser()
        
        try:
            response = chain.invoke({"files": json.dumps(filenames)})
            # Clean up response to ensure it's valid JSON
            response = response.strip()
            if response.startswith("```json"):
                response = response[7:-3]
            elif response.startswith("```"):
                response = response[3:-3]
                
            return json.loads(response)
        except Exception as e:
            print(f"Error in planning phase: {e}")
            return {f: "Unsorted" for f in filenames}

    def verify_content(self, filename: str, proposed_folder: str, content_snippet: str) -> str:
        """
        Step 2: Content Verification
        Verify if the file content matches the proposed folder.
        """
        # If content was skipped (binary/large), trust the filename plan
        if content_snippet.startswith("[") and content_snippet.endswith("]"):
            return proposed_folder
            
        prompt = ChatPromptTemplate.from_template(VERIFICATION_PROMPT)
        chain = prompt | self.llm | StrOutputParser()
        
        try:
            response = chain.invoke({
                "filename": filename,
                "proposed_folder": proposed_folder,
                "content_snippet": content_snippet
            })
            return response.strip()
        except Exception as e:
            print(f"Error in verification phase for {filename}: {e}")
            return proposed_folder
