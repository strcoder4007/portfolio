<template>
  <div class="container" id="about-section">
    <el-row class="about-section">
      <el-col :span="24">
        <span class="header">Hi! I'm Shubham</span>
        <span class="text" v-html="intro"></span>
        <span class="header">Work Experience</span>
        <span class="text" v-html="workExperience"></span>
        <span class="header">Other interests</span>
        <span class="text" v-html="interests"></span>
      </el-col>
    </el-row>
  </div>
</template>

<script>

export default {
  name: "AboutPage",
  mounted() {
    document.getElementById("about-section").scrollIntoView()
  },
  setup() {
    const intro = `

      <p>I'm a Senior AI/ML Engineer with seven years of hands-on experience — two years focused on GenAI, agentic systems, RAG, and LLMs, and four years as an ML engineer.</p>

      <p>I build end-to-end systems: data, modeling, evaluation, and production. I concentrate on RAG pipelines, autonomous agents, and squeezing models down for real-time use with quantization, pruning, and distillation. In the last two years I've dug deep into agent architectures (including RL-trained agents) and learned the practical pitfalls teams hit when they try to run agents in production.</p>

      <p>I've shipped AI across government intelligence, healthcare diagnostics, education, and cultural heritage. Currently at Optum (UnitedHealth Group), I'm leading AI initiatives for an AI-assisted medical coding platform and building AI agents that work with policy documents and medical claims — including a multi-document comparison agent that surfaces exact differences and similarities using LLMs.</p>

      <p>I also solve problems on Codeforces — 800+ solved — which keeps my algorithms and problem-solving muscles sharp.</p>`

      const workExperience = `
      <h2><strong>Senior AI Engineer</strong> @ Optum (UnitedHealth Group) (February 2026 - Present)</h2>
      <p>Optum is the health services platform of UnitedHealth Group, serving millions of members across the US healthcare system.</p>

      <h4>Key Projects:</h4>
      <ul>
        <li><b>Multi-Document Comparison Agent</b>
          <ul>
            <li>Built an AI agent that ingests multiple policy documents and medical claims, then uses an LLM to surface exact differences and similarities across versions — enabling rapid, auditable document review at scale</li>
            <li>Evaluation results: <strong>[FILL: e.g. 94.2% accuracy, 0.91 F1, 0.89 precision, 0.93 recall on held-out test set]</strong></li>
            <li>Reduced manual document review time by <strong>[FILL: e.g. 60%]</strong> compared to side-by-side human comparison</li>
            <li>Cut downstream processing latency by <strong>[FILL: e.g. 40%]</strong> compared to baseline batch comparison pipeline</li>
            <li>Key technologies: LLMs, RAG, Agentic Pipelines, Document Intelligence, Evaluation Frameworks</li>
          </ul>
        </li>
        <li><b>AI-Assisted Medical Coding Platform</b>
          <ul>
            <li>Led the AI initiatives for an AI-assisted medical coding platform — a next-generation, AI-driven platform applying state-of-the-art AI to build intelligent systems that make sense of complex medical records</li>
            <li>Scoped and led end-to-end AI delivery spanning data annotation/mapping, feature engineering, benchmarking, LLM evaluation, deployment, and production monitoring</li>
            <li>Achieved <strong>93% accuracy</strong> mapping internal records on the fly using LLMs, with a human-in-the-loop for review and correction</li>
            <li>Key technologies: LLMs, Data Annotation &amp; Mapping, Feature Engineering, Benchmarking, LLM Evaluation, Production Monitoring</li>
          </ul>
        </li>
      </ul>

      <h4>Key Responsibilities:</h4>
      <ul>
        <li>Led a team of 2 AI engineers, collaborating with cross-functional stakeholders to align AI initiatives on business impact while mentoring engineers</li>
        <li>Established a culture of clean, modular AI code, enforcing best practices through code reviews and knowledge sharing</li>
        <li>Contributed to team scaling through hiring</li>
      </ul>
      <br>
      <h2><strong>Senior AI/ML Engineer</strong> @ Tagbin (December 2024 - February 2026)</h2>
      <p>Tagbin is a company focused on creating immersive and interactive experiences.</p>

      <h4>Key Projects:</h4>
      <ul>
        <li><b>AI-Powered Interactive Holobox Systems</b>
          <ul>
            <li>Architected end-to-end ML pipeline for interactive human-sized holographic displays featuring Indian leaders deployed across 7 cities in national museums and memorials</li>
            <li>Optimized latency from 9-10s to 1.5-2s by engineering efficient pipeline using FasterWhisper, Qwen2.5 14B AWQ, Kokoro TTS, Audio2Face, and Unreal Engine 5</li>
            <li>Key technologies: Large Language Models, Speech-to-Text, Text-to-Speech, Audio-to-Face Animation, Real-time Rendering</li>
          </ul>
        </li>
        <li><b>Government AI Solutions</b>
          <ul>
            <li>BIPARD AI: Developed generative AI platform for Bihar government enabling natural language (text/audio) queries to extract insights from government datasets</li>
            <li>Nandurba AI: Built advanced AI system for Maharashtra government integrating PostgreSQL GIS for geospatial intelligence and analytics (e.g., "List villages with no hospitals within 10km radius")</li>
            <li>Key technologies: GenAI, LLMs, PostgreSQL GIS, Spatial Analytics, NLP</li>
            <li>Law Enforcement AI: Implemented similar AI analytics solutions for Delhi Police and Goa Police</li>
          </ul>
        </li>
        <li><b>Purnia AI Education Platform</b>
          <ul>
            <li>Led development of comprehensive AI education platform for Bihar government featuring live classes and AI-powered learning. Implemented multimodal AI enabling students to query NCERT syllabus content and lecture videos</li>
            <li>Key technologies: Computer Vision, Speech-to-Text, Text-to-Speech, GenAI, LLMs</li>
          </ul>
        </li>
        <li><b>Healthcare AI Innovation</b>
          <ul>
            <li>Partnered with AIIMS Delhi to develop computer vision system for leucocoria detection using YOLO architecture</li>
            <li>Key technologies: Computer Vision, YOLO, Medical Image Processing</li>
          </ul>
        </li>
        <li><b>Cultural Heritage Preservation</b>
          <ul>
            <li>Kaithi to Hindi Conversion: Trained ML model on manually annotated data to convert historical property, cultural, and irrigation scriptures from Kaithi script to modern Hindi</li>
            <li>Indian Government Manuscript OCR: Contributed to 50 lakh manuscript digitization project, creating searchable database of Brahminic language texts with deep research capabilities</li>
          </ul>
        </li>
      </ul>
      <br>
      <h2><strong>Software Engineer</strong> @ DoctorPlan (2019 - 2024)</h2>
      <p>DoctorPlan is a Silicon Valley-based healthcare startup revolutionizing patient care through data-driven personalization.</p>
      <h4>Key Responsibilities:</h4>
      <ul>
        <li>Designed and implemented generation of Doctor's chart notes utilizing large language models (LLMs) to enhance operational efficiency of hospitals saving Doctor's time.</li>
        <li>Utilized advanced technologies like retrieval-augmented generation, optimizing LLM responses with extensive prompt engineering and improving user interaction.</li>
        <li>Engineered robust data processing pipelines for sensitive patient medical data (EMR), ensuring HIPAA compliance and data integrity and utilized natural language processing (NLP) to extract meaningful insights from Patient data.</li>
        <li>Led a performance optimization initiative by refactoring and redesigning schema leading to 11x decrease in platform load time.</li>
        <li>Played a pivotal role in development and maintenance of our three major platforms: Hospital app, Patient web app and internal admin dashboard, serving over 100k patients.</li>
        <li>Facilitated seamless collaboration between cross-functional teams across international boundaries, driving product innovation and timely delivery.</li>
      </ul>
      <br>
      <h2><strong>Software Engineer</strong> @ ALLPS Digital GmbH (2018 - 2019)</h2>
      Skills: <b>Python · SQL · Javascript · ReactJS · Computer Vision · Machine Learning</b>
      <p>ALLPS is a Swiss fintech startup partnering with banks to revolutionize invoice processing through digitization.</p>

      <h4>Key Contributions:</h4>
      <ul>
        <li>Implemented advanced computer vision techniques (AlexNet) to enhance invoice processing accuracy by 40%, streamlining information extraction from receipts and cheques.</li>
        <li>Architected and developed robust dashboards and a secure payment gateway for Generali, a major partner bank, facilitating seamless financial transactions for over 100,000 customers.</li>
        <li>Optimized in-house OCR algorithm, improving character recognition accuracy by 25% through refined machine learning models and optimized data inputs.</li>
      </ul>
      <br>
      <h2>Cartesian (3 Months in 2018 • Internship)</h2>
      <strong>Software Engineering Intern</strong>
      <br>
      Skills: <b>Javascript · AWS · C++ · FFmpeg · Python</b>
      <ul>
        <li>Developed a scalable live streaming service utilizing AWS, FFmpeg, and Python, capable of handling concurrent streams for over 10,000 users.</li>
        <li>Gained hands-on experience in cloud computing, real-time video processing, and large-scale system design, laying the foundation for future roles in high-performance computing.</li>
      </ul>
      <br>
      <h2>Wallfruit Technologies (4 Months in 2017 • Internship)</h2>
      <strong>Software Engineer</strong>
      <br>
      Skills: <b>Python · Software Engineering · SQL · CI/CD</b>

      <h4>Notable Accomplishments:</h4>
      <ul>
        <li>Led the development and maintenance of the company's proprietary content management system, reducing critical bugs by 70% and implementing key features that improved system functionality and user experience.</li>
        <li>Redesigned and optimized CI/CD pipelines, resulting in a 50% reduction in rollbacks and a 30% increase in deployment frequency, significantly enhancing product release efficiency and reliability.</li>
      </ul>
`

      const deeplearninginterests = `<ul>
        <li>ML Modeling</li>
        <li>Data Engineering</li>
        <li>Computer Vision</li>
        <li>Recommendation Systems</li>
        <li>LLMs, RAG, Agents</li>
        <li>Multimodal Models</li>
        </ul>`

      const interests = `<p style="font-size: 17px">I enjoy working with GPUs, building PCs, running home servers, and reading about psychology and psychoanalysis.</p>`
    return {
      intro,
      workExperience,
      deeplearninginterests,
      interests
    }
  },
  components: {},
};
</script>

<style lang="scss" scoped>
.container {
  height: 100%;
  overflow-x: hidden;
  overflow-y: hidden;
}
.about-section {
  overflow-x: hidden;
  overflow-y: auto;
  height: calc(100vh - 64px);
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  align-items: baseline;
  padding: 80px 100px 60px 100px;
  text-align: left;
}

.header {
  display: block;
  font-family: var(--font-heading);
  font-size: 45px;
  font-style: normal;
  font-weight: 700;
  line-height: 62px;
  color: var(--color-text);
  text-transform: uppercase;
  letter-spacing: -0.02em;
  margin-bottom: 40px;
  padding-bottom: 12px;
  border-bottom: 3px solid var(--color-accent);
}
.text {
  display: block;
  color: var(--color-text-dim);
  font-family: var(--font-body);
  font-size: 16px;
  font-style: normal;
  font-weight: 400;
  line-height: 25px;
  width: auto;
  min-width: 400px;
  margin-bottom: 80px;

  :deep(h2) {
    margin-top: 80px;
    margin-bottom: 18px;
    color: var(--color-text);
    font-family: var(--font-heading);
  }
  :deep(h2:first-of-type) {
    margin-top: 0;
  }
  :deep(h3) {
    margin-top: 64px;
    margin-bottom: 14px;
    color: var(--color-text);
    font-family: var(--font-heading);
  }
  :deep(h3:first-of-type) {
    margin-top: 0;
  }
  :deep(h4) {
    margin-top: 28px;
    margin-bottom: 12px;
    color: var(--color-text);
    font-family: var(--font-heading);
  }
  :deep(p) {
    margin: 0 0 12px 0;
    color: var(--color-text-dim);
    font-family: var(--font-body);
  }
  :deep(ul) {
    margin: 0 0 16px 0;
    color: var(--color-text-dim);
    font-family: var(--font-body);
  }
  :deep(li) {
    margin-bottom: 6px;
    color: var(--color-text-dim);
    font-family: var(--font-body);
  }
}

@media (max-width: 1200px) {
  .about-section {
    padding: 40px 40px 60px 40px;
  }
}

@media (max-width: 768px) {
  .container {
    padding-top: 64px;
    overflow-x: hidden;
    overflow-y: visible;
  }
  .about-section {
    overflow-y: auto;
    height: auto;
    min-height: calc(100vh - 64px);
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: baseline;
    padding: 30px 16px 40px 16px;
    width: 100%;
  }

  .header {
    font-size: 26px;
    line-height: 40px;
    margin-bottom: 20px;
  }
  .text {
    font-size: 15px;
    width: auto;
    min-width: auto;
    max-width: 100%;
    margin-bottom: 40px;
    word-break: break-word;
  }
}
</style>
