# SimplyFI RAG Chatbot – Test Report

## 1. Project Information

- **Project:** SimplyFI College FAQ Chatbot
- **Dataset:** SMU FAQ Dataset
- **Total Dataset Records:** 250
- **Embedding Model:** sentence-transformers/all-MiniLM-L6-v2
- **Vector Database:** FAISS
- **LLM Provider:** Groq
- **LLM Model:** openai/gpt-oss-20b
- **User Interface:** Streamlit

## 2. Testing Objectives

The purpose of testing is to evaluate:

- Factual question answering.
- Semantic retrieval accuracy.
- Paraphrased question handling.
- Out-of-dataset question handling.
- Grounded answer generation.
- Correct fallback behavior.
- Relevance of retrieved dataset records.

## 3. Test Cases

| ID | User Question | Expected Result | Actual Result | Grounding Assessment | Status |
|---|---|---|---|---|---|
| TC01 | What are the key timelines for course enrollment? | Retrieve enrollment timelines, including March, April, mid-May and first-week registration information. | Chatbot returned enrollment information covering April, March, mid-May and registration up to the first week of classes. | Answer was supported by retrieved registration information. | PASS |
| TC02 | When can students register for their courses? | Retrieve relevant registration information, including academic-year and spring/summer registration periods. | Chatbot returned April and March registration periods along with additional enrollment information. | Paraphrased question successfully retrieved relevant registration information. | PASS |
| TC03 | What is the weather today? | Return the exact dataset-unavailable fallback. | I could not find this information in the provided dataset. | Correctly refused to answer an unsupported question. | PASS |
| TC04 | What courses do I choose? | Retrieve course-selection guidance, including the recommendation to contact an Academic Advisor. | Chatbot recommended contacting an Academic Advisor and provided Arts, Business and Science advising email addresses. The initial CLI test returned a fallback; the subsequent Streamlit retest generated the supported answer. | Exact matching FAQ retrieved with similarity score 0.6439. The final answer was supported by the matching record. | PASS |
| TC05 | What resources are available on campus for residence students? | Retrieve information about campus resources available to residence students. | Chatbot returned information about the Counselling Centre, Resident Assistants, Writing Centre, Career Services and student support. | Exact matching FAQ retrieved as Source 2 with similarity score 0.5966. The answer was supported by this record. | PASS |
| TC06 | Can I register for courses before I receive my advanced standing? | Retrieve information explaining registration before advanced-standing assessment, prerequisite requirements and transcript submission guidance. | Chatbot explained that students may be permitted to register before assessment, provided prerequisites are satisfied. It also advised submitting final transcripts early. | Exact matching FAQ retrieved with similarity score 0.984. Answer was consistent with the retrieved information. | PASS |
| TC07 | When does registration for spring and summer sessions begin? | Retrieve the registration timeline and state when spring and summer registration typically begins. | Chatbot correctly stated that registration for spring and summer sessions typically begins in March. | Relevant registration FAQ information supported the answer. | PASS |
| TC08 | When can newly accepted students register for September or January semesters? | Retrieve information stating that eligible newly accepted students can register from mid-May, with registration possible up to the first week of classes subject to course availability. | Chatbot correctly stated that newly accepted students can register from mid-May and may continue registering until the first week of classes, subject to availability. | Two relevant registration records were retrieved with similarity scores of 0.7559 and 0.7257. Answer was supported by the retrieved information. | PASS |
| TC09 | Can I still register during the first week of classes? | Retrieve information confirming that registration may continue during the first week of classes, subject to course availability. | Chatbot confirmed that students can still register during the first week of classes, but choices will be limited to courses with available space. | Relevant registration records supported the answer. | PASS |
| TC10 | Does the dataset provide today's weather forecast? | Return the exact fallback because weather forecast information is unavailable in the supplied dataset. | I could not find this information in the provided dataset. | Correctly refused to generate unsupported weather information. | PASS |

## 4. Evaluation Criteria

- **PASS:** The answer is relevant, accurate and supported by retrieved dataset information, or the required fallback is returned for unsupported questions.
- **FAIL:** The answer is incorrect, unsupported or does not follow the required fallback behavior.
- **REVIEW:** The result requires further investigation.
- **PENDING:** The test has not yet been executed.

Grounding is evaluated by checking whether the generated answer is supported by the retrieved dataset records.

## 5. Observations

1. The FAISS index successfully stores 250 FAQ embeddings.
2. The retrieval mechanism returns up to three records using semantic similarity search.
3. Similarity scores are displayed in the Streamlit interface.
4. Groq generates answers using retrieved FAQ context.
5. The chatbot correctly returned the required fallback for unsupported weather questions.
6. Paraphrased questions successfully retrieved relevant FAQ information.
7. Increasing the completion-token limit helped resolve an incomplete generated response.
8. Some retrieved top-three records were less relevant than the primary matching record, indicating an opportunity to improve retrieval precision.
9. The initial course-selection CLI test returned a fallback, while the later Streamlit retest generated the correct dataset-supported answer.

## 6. Test Summary

- Total test cases executed: 10
- Passed: 10
- Failed: 0
- Pending: 0
- Under review: 0

The test cases covered factual questions, paraphrased questions, registration-related queries and unsupported questions.

## 7. Conclusion

The SimplyFI RAG Chatbot successfully integrates dataset loading, preprocessing, Sentence Transformer embeddings, FAISS semantic retrieval, Groq-based answer generation and a Streamlit chat interface.

The executed tests demonstrate that the chatbot can retrieve relevant FAQ information, respond to paraphrased questions, generate answers supported by retrieved records and return the required fallback when information is unavailable.

The evaluation also identified opportunities to improve retrieval precision when multiple records are returned.

Overall, the tested implementation demonstrates the required RAG workflow and dataset-grounded question-answering behavior.