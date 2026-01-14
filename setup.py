"""
Setting up configuration for LoRA Task Assistant.
"""

from setuptools import setup, find_packages

setup(
    name="lora-task-assistance",
    version="0.1.0",
    description="LoRA based Task Assistance for personalized AI models",
    author="Ra-ja01",
    packages=find_packages(),
    python_requires=">=3.14",
    install_requires=[
        "torch>=2.2.1",
        "transformers>=4.41.2",
        "peft>=0.8.2",
        "datasets>=2.19.0",
        "accelerate>=0.28.0",

    ],
)