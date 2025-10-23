import os
import logging
from google.adk.agents import Agent
from .tools import all_tools

# --- 1. 配置日志 (只在这里配置一次) ---
# 将日志级别设置为 INFO，这样可以看到 ADK 内部的重要步骤
# 同时也会捕获你自己代码里的 INFO 级别的日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
# 获取一个 logger 实例，用于本文件
logger = logging.getLogger(__name__)


# --- 2. 动态加载主技能指令 ---
try:
    skill_file_path = os.path.join(os.path.dirname(__file__), 'skills', 'Print_skill.md')
    logger.info(f"Attempting to load skill file from: {skill_file_path}")

    with open(skill_file_path, 'r', encoding='utf-8') as f:
        main_instruction = f.read()
    logger.info("Skill file loaded successfully.")

except FileNotFoundError:
    logger.error(f"FATAL: Skill file not found at {skill_file_path}. Please check the path.")
    main_instruction = "Error: Could not load main instruction file." # 提供一个回退指令


# --- 3. 创建并配置 Agent ---
logger.info("Initializing agent 'dynamic_skill_agent'...")
root_agent = Agent(
    name="dynamic_skill_agent",
    instruction=main_instruction,
    tools=all_tools,
    model='gemini-2.5-flash',
)
logger.info("Agent initialized successfully.")