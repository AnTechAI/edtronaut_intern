# AI Engineer Intern Take-home Assignment 2.0 - Complete Requirements Document

## 📌 Assignment Information

**Role:** AI Engineer Intern  
**Product Focus:** Building the "AI Co-Worker" Engine  
**Time Expectation:** ~3 Days  
**Submission Format:** PDF Report / Deck + GitHub Gist/Repo

### Tech Stack (Flexible):
- **Programming Language:** Python
- **Web Framework:** FastAPI
- **AI Frameworks (Optional):** LangChain/LangGraph/AutoGen
- **Vector Database (Choose 1):** FAISS/Milvus/Pinecone/Qdrant
- **LLM API:** Any (OpenAI / Claude / Gemini / Mistral, DeepSeek, etc.)

---

## 📧 Submission Instructions

**AI Tools Usage Policy:**
- You may use AI tools
- Note: Since AI is accessible to everyone, this is the opportunity to assess candidate's:
  - Critical thinking
  - Prompt engineering skill
  - Domain expertise (if any)

---

## 🎯 What We're Assessing

1. **AI Engineering and AI ops**
2. **AI System Design Thinking**
3. **Critical Thinking, & Learning agility**

---

## 📋 2. THE ASSIGNMENT (THE ASK)

## 2.1 The Mission

### Current State: AI Assessment Engine

**What We've Built:**
- AI Assessment Engine to analyze learners' submissions
- Provides rubric-based scoring
- Provides narrative feedback:
  - Overall score
  - Criteria breakdown
  - "What you did well / What to improve"

### Next Step: AI Co-workers and Stakeholders

**The Goal:**
Enable Users / Simulation Takers to work, talk, and collaborate with AI Co-workers and Stakeholders inside the simulation, just like how people collaborate with colleagues, cross-function teams to solve real business problems in real world.

**Concept:**
Think of these AI entities as NPCs (Non Player Characters) in a game, but for the workplace.

**Examples:**
- A demanding marketing director
- A skeptical data scientist
- A friendly but busy project manager

### Your Challenge

**Design and prototype the AI engine behind these co-workers.**

Design the architecture for an AI Co-worker Engine (like AI Non-Player Character (NPC) Engine in Gaming) that powers these virtual colleagues. 

**We want you to conceptualize how we can create AI agents that don't just "answer questions" but act with:**
- **Personality**
- **Memory**
- **Specific business functions and goals** to collaborate with the user

---

## 2.2 The Scenario Context

### Pilot Program
The team wants to pilot a new simulation track where learners practice different skill sets by chatting with AI co-workers.

### Simulation Example
Here is the Simulation Example for you to design the AI Co-worker Engine so that Simulation Taker can work and interact with.

**Simulation Title:** HRM Talent & Leadership Development - Gucci Global Group

**Important Note:** 
This is the Simulation Content of HRM Talent & Leadership Development - Gucci Global Group. Please note that this is a specific example for your ease of comprehension. In reality, the AI Engineer will need to build an AI Co-worker Engine that would work for **cross simulations**, not just one single simulation like this.

---

### 08. HRM Talent & Leadership Development - Gucci 2.0

#### 🎯 AI Environment - AI Co-worker

**AI Coworkers (toggle on/off):**

##### 1. AI Co-worker 1 - Gucci Group CEO
**Responsibilities and Knowledge:**
- Hold insights about Gucci Group, its mission, company culture and NDA
- Can defend the Group DNA
- Direction for each brand autonomy vs. group needs

##### 2. AI Co-worker 2 - Gucci Group CHRO
**Responsibilities and Knowledge:**
- Provide direction about Group HR's mission:
  - **(a)** Identify and develop talent AND
  - **(b)** Increase inter-brand mobility WHILE
  - **(c)** Supporting (not imposing on) brand DNA
- The Competency Framework:
  - Vision
  - Entrepreneurship
  - Passion
  - Trust

##### 3. AI Co-worker 3 - Employer Branding & Internal Communications Regional Manager
**Responsibilities and Knowledge:**
- Can share regional insights about the current status
- Specific status from the brand company regarding competency framework
- Potential training needs
- Challenges for rolling out the new competency and process

---

#### AI Tools In-Sim

Available tools within the simulation:
- **Prompt library** (headlines, disclaimers)
- **KPI calculator**
- **Simple A/B simulator**
- **One-click "portfolio pack" export** (plan + posts + exec update)
  - Employer-readable outputs per your principle

#### Safety Guardrails

Requirements for responsible AI:
- AI suggestions are drafts
- Learners must confirm sources
- No wagering language
- Use neutral phrasing
- (Consistent with Microsoft's public comms around responsible features.)

---

## 2.3 [ASK] The Deliverables

**Important:** Please provide a solution covering the following four sections. We value **system thinking, clarity, and creativity over perfect code.**

---

### Part 1: Persona & Interaction Design of the AI Co-worker(s) / NPC (The Logic)

**Central Question:** How do we make AI characters feel like real co-workers (no video generation required)?

#### 1.1 Persona Definition
**Task:** Define the system prompt/profile for the chosen Co-worker/NPC.

**Example to consider:** What are their hidden constraints?
- E.g., "The Engineering Lead is helpful but refuses to work weekends and hates changing APIs"

**What to Include:**
- Core personality traits
- Professional role and expertise
- Hidden constraints and boundaries
- Communication style
- Goals and motivations
- Business function
- Knowledge domain

#### 1.2 Dialogue Flow
**Task:** Provide a scripted example of interactions between the User (Simulation Taker) and the Co-worker/NPC.

**Required Examples:**
1. **"Good" interaction** - Demonstrate successful collaboration
2. **"Bad" interaction** - Demonstrate problematic or ineffective exchange

**Show:**
- How the NPC responds to different user approaches
- Personality consistency
- Role-appropriate responses
- Natural conversation flow

#### 1.3 State Management
**Task:** Explain how the Co-worker/NPC remembers the conversation.

**Example Scenario:** 
If the User / Simulation Taker annoys them in Turn 1, how does that affect Turn 5?

**Consider:**
- Memory persistence
- Emotional state tracking
- Relationship dynamics
- Context awareness
- Long-term conversation impact

---

### Part 2: System Architecture (The Engine)

**Central Question:** How do we build this at scale (model to make it replicable across different simulations)?

#### 2.1 High-Level Diagram
**Task:** Sketch the architecture (Boxes & Arrows are acceptable).

**Must Show:**
- How the User Front-End talks to the Orchestration Layer
- How the Orchestration Layer connects to the LLM
- Data flow between components
- Key system components and their interactions

**Components to Consider:**
- User Interface Layer
- API Gateway
- Orchestration/Routing Layer
- LLM Service
- Vector Database
- State Management
- Tool Integration Layer
- Safety/Guardrail Layer

#### 2.2 Tool Use
**Task:** Determine if and how the Co-worker / NPC needs access to tools.

**Example Question:** 
Can the "Engineering Lead" Co-worker / NPC actually look up a fake JIRA ticket? How would you implement that?

**Consider:**
- What tools are needed for realistic interactions?
- How to integrate tool calling?
- Mock vs. real data sources
- Tool response formatting
- Error handling for tool calls

**Potential Tools:**
- Document retrieval
- KPI calculators
- Data lookups
- Scheduling systems
- Communication platforms

#### 2.3 Latency vs. Quality
**Task:** Address the trade-off between response speed and quality.

**The Challenge:**
Real-time chat needs speed. How would you handle the trade-off between a complex RAG (Retrieval-Augmented Generation) pipeline and a fast response time?

**Consider:**
- Response time targets (< 2 seconds ideal)
- RAG pipeline complexity
- Caching strategies
- Async processing
- Progressive responses
- Model selection (speed vs. capability)
- Pre-processing optimizations
- Token usage optimization

**Trade-off Analysis:**
- When to use full RAG pipeline
- When to use cached responses
- When to use lighter models
- Hybrid approaches

---

### Part 3: The "Director" Layer - Supervisor Agent (Orchestration)

**Concept:** In a game, a 'Director' controls the pacing. In our simulation, an AI must ensure the User / Simulation Taker stays on track.

#### 3.1 Supervisor Agent Method
**Task:** Propose a method for a Supervisor Agent (invisible to the user) that monitors the chat.

**The Supervisor Agent Should:**
- Monitor conversation flow
- Track simulation objectives
- Detect when users are off-track
- Trigger appropriate interventions
- Remain invisible to the user
- Ensure learning objectives are met

**Design Considerations:**
- How does it monitor conversations?
- What metrics does it track?
- When does it intervene?
- How does it communicate with NPCs?
- How to maintain transparency while being invisible?

#### 3.2 Scenario: Getting Unstuck
**Task:** Address the specific scenario below.

**Scenario Problem:** 
The User / Simulation Taker is getting stuck and the conversation is going in circles.

**Questions to Answer:**
1. How does your system detect this?
2. How does it trigger a subtle hint from the Co-worker / NPC?
3. How does it keep the simulation on track?

**Detection Strategies:**
- Repetitive message patterns
- Lack of progress on objectives
- Time spent on single topic
- Sentiment analysis
- Topic drift detection

**Intervention Strategies:**
- Subtle hints through NPC dialogue
- Redirect questions
- Provide context clues
- Suggest next steps
- Offer alternative approaches

---

### Part 4: Prototype / Implementation Strategy

**Task:** Show us you can build it.

**Time Constraint Option:** 
In case of time constraint, you can focus on **1 AI Co-worker out of the 3** from Gucci Simulation. You have the flexibility to choose any of the 3.

**Available Choices:**
1. Gucci Group CEO
2. Gucci Group CHRO
3. Employer Branding & Internal Communications Regional Manager

#### 4.1 Tech Stack
**Task:** Specify which frameworks you would use and justify your choices.

**Framework Examples:**
- LangChain
- AutoGen
- OpenAI Assistants API
- Local Llama-3
- Other options

**Justify Based On:**
- Scalability
- Ease of development
- Performance
- Cost
- Maintenance
- Community support
- Integration capabilities

**Components to Specify:**
- **LLM Provider:** Which and why?
- **Framework:** Which orchestration framework?
- **Vector DB:** Which and why?
- **API Framework:** FastAPI or alternative?
- **State Management:** Redis, PostgreSQL, etc.?
- **Deployment:** Docker, K8s, serverless?

#### 4.2 Pseudocode or Snippet
**Task:** Write a small Python function or pseudocode class demonstrating implementation.

**Required Example:**
```python
class NPCAgent:
    """
    A runnable script that takes:
    - persona_id
    - user_message
    
    And returns:
    - assistant_message
    - state_update
    - safety_flags
    """
```

**Must Demonstrate:**
1. How to initialize the character with its persona
2. How to handle the User / Simulation Taker's message
3. State management
4. Safety checks
5. Response generation

**Code Requirements:**
- Clear structure
- Well-commented
- Handles basic error cases
- Shows integration points
- Demonstrates key concepts

**Additional Implementation Details:**
- Configuration management
- Prompt templates
- Memory/context handling
- Tool integration
- Response validation

---

## 2.4 Evaluation Criteria

**Important Note:** We are not looking for a fully functional product / engine, but a **feasible engineering plan**.

### We Will Assess You On:

#### 1. Role-Playing Fidelity
**Question:** Does your design allow for distinct, consistent AI personalities and business functions/goal that character is supposed to be, or does it just sound like ChatGPT?

**Evaluation Focus:**
- Personality distinctiveness
- Consistency across interactions
- Business function authenticity
- Character depth
- Realistic workplace behavior
- NOT generic chatbot responses

**Good Signs:**
- NPCs have unique voices
- They maintain character under pressure
- They have specific expertise and limitations
- They react differently to same inputs
- They show professional behaviors and quirks

**Bad Signs:**
- All NPCs sound the same
- Generic "helpful assistant" tone
- No personality differentiation
- Inconsistent character behavior

#### 2. Architecture Soundness
**Question:** Is your technical approach systematic, scalable and modern?

**Evaluation Focus:**
- System design quality
- Scalability considerations
- Modern best practices
- Technical feasibility
- Clear component separation
- Maintainability

**Good Architecture Shows:**
- Clear separation of concerns
- Scalable design patterns
- Modern tech stack
- Efficient data flow
- Proper abstraction layers
- Extensibility

**Areas to Address:**
- Can it handle multiple simulations?
- Can it support many concurrent users?
- Is it cost-effective?
- Can it be easily modified?
- Does it follow industry standards?

#### 3. Problem Solving
**Question:** Did you anticipate edge cases?

**Example Edge Cases:**
- What if the User / Simulation Taker tries to "jailbreak" the AI Co-worker / NPC?
- What if user talks about unrelated topics?
- Etc.

**Types of Edge Cases to Consider:**

**Security & Safety:**
- Jailbreak attempts
- Prompt injection
- Inappropriate content
- Privacy violations
- Data leakage

**User Behavior:**
- Off-topic conversations
- Hostile interactions
- Extremely short/long messages
- Rapid-fire questions
- Non-English input
- Gibberish or test inputs

**Technical:**
- API failures
- Timeout issues
- State corruption
- Concurrent access conflicts
- Rate limiting
- Database failures

**Simulation-Specific:**
- User completing objectives too quickly
- User completely stuck
- User trying to break character
- User asking for hints directly
- User gaming the system

**Response Quality:**
- Hallucinations
- Contradictory responses
- Loss of context
- Inappropriate formality level
- Inconsistent personality

**Evaluation Looks For:**
- Proactive thinking
- Defensive design
- Graceful degradation
- Error handling strategies
- Safety mechanisms
- Fallback plans

---

## 3. APPENDIX

### 3.1 FAQs

#### Q1: Can I use any vector DB or reranker?
**Answer:** Yes—justify your choice and show the impact (even small, e.g., hits@k).

**What to Include:**
- Which vector DB you chose
- Why you chose it
- Performance metrics (even if estimated)
- Trade-offs considered
- Alternatives you evaluated

#### Q2: What if I can't meet the latency/cost targets?
**Answer:** Tell us where the bottleneck is, show metrics, and propose mitigations.

**What to Include:**
- Identify specific bottlenecks
- Provide metrics (measured or estimated)
- Explain root causes
- Propose specific solutions
- Show understanding of trade-offs
- Suggest optimization strategies

#### Q3: What if I don't have paid API credits?
**Answer:** You may mock token usage/cost and explain what would change with a paid tier.

**What to Include:**
- Mock the token usage calculations
- Estimate costs based on pricing
- Explain limitations of free tier
- Describe what paid tier enables
- Show you understand cost implications
- Demonstrate cost-awareness in design

---

### 3.2 Competitive Landscape

**Reference for other Upskilling, Reskilling and Workforce Development & Infrastructure**

*[Note: The document mentions this section but does not provide specific competitors or details in the provided content]*

**What This Implies:**
- Awareness of competitive landscape is valued
- You may want to research similar platforms
- Understanding market context is beneficial
- Optional: Reference similar solutions in your proposal

**Potential Research Areas:**
- Other job simulation platforms
- AI-powered learning platforms
- Corporate training solutions
- Skill development platforms
- VR/AR training systems

---

## 📊 Summary of All Deliverables

### Required Deliverables Checklist

**Part 1: Persona & Interaction Design**
- [ ] Persona definition for chosen NPC(s)
- [ ] System prompt/profile
- [ ] Hidden constraints documented
- [ ] "Good" interaction example (scripted)
- [ ] "Bad" interaction example (scripted)
- [ ] State management explanation
- [ ] Memory persistence strategy

**Part 2: System Architecture**
- [ ] High-level architecture diagram
- [ ] Component descriptions
- [ ] Data flow explanation
- [ ] Tool integration design
- [ ] Tool implementation approach
- [ ] Latency vs. quality analysis
- [ ] Trade-off strategies

**Part 3: Director Layer / Supervisor Agent**
- [ ] Supervisor agent method proposed
- [ ] Monitoring approach described
- [ ] Stuck scenario detection method
- [ ] Intervention trigger mechanism
- [ ] Hint delivery strategy
- [ ] Track maintenance approach

**Part 4: Prototype / Implementation**
- [ ] Tech stack specified and justified
- [ ] Framework choices explained
- [ ] Pseudocode/code snippet provided
- [ ] NPCAgent class or equivalent
- [ ] Initialization demonstration
- [ ] Message handling demonstration
- [ ] Returns: assistant_message, state_update, safety_flags

**Documentation & Presentation**
- [ ] Clear explanations
- [ ] Visual diagrams
- [ ] Code examples
- [ ] Edge cases addressed
- [ ] Evaluation criteria addressed

---

## 🎯 Key Success Principles

### 1. System Thinking Over Perfect Code
- Focus on holistic design
- Show you understand the big picture
- Connect components logically
- Think about scalability from the start

### 2. Clarity in Communication
- Clear diagrams
- Well-explained decisions
- Logical flow
- Easy to understand explanations

### 3. Creativity in Solutions
- Innovative approaches
- Thoughtful design choices
- Original ideas
- Beyond obvious solutions

### 4. Feasibility Over Perfection
- Practical solutions
- Realistic implementations
- Honest about limitations
- Viable engineering plan

### 5. Cross-Simulation Thinking
- Don't design just for Gucci example
- Think about reusability
- Consider multiple use cases
- Generalized approach

---

## ⚠️ Important Reminders

1. **Cross-Simulation Requirement:** While the example is HRM/Gucci simulation, your engine must work across different simulations and industries

2. **No Video Generation:** Focus on interaction logic, personality, and behavior - NOT visual/video generation

3. **AI Tools Allowed:** You can use AI to help, but demonstrate YOUR critical thinking and engineering judgment

4. **Feasible Plan > Perfect Code:** We want to see your thinking process and system design, not production-ready code

5. **Focus Options:** If time-constrained, you can focus on implementing just 1 AI Co-worker in Part 4

6. **Time Management:** 3 days total - plan accordingly:
   - Day 1: Research, design, persona development
   - Day 2: Architecture, supervisor design, prototyping
   - Day 3: Documentation, deck creation, refinement

7. **Edge Cases Matter:** Demonstrating you've thought about what could go wrong shows maturity

8. **Justify Choices:** Every technical decision should have a clear rationale

9. **Safety First:** Remember the safety guardrails - responsible AI is important

10. **User Experience:** Keep the learner's experience central to your design

---