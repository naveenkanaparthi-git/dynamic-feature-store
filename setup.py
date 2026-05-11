from setuptools import setup, find_packages

setup(
    name='dynamic-feature-store',
    version='0.1.0',
    description='Scalable, real-time feature engineering for ML models',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/dynamic-feature-store',
    packages=find_packages(),
    install_requires=[
        'feast',
        'apache-kafka-python',
        'pandas>=2.0',
        'tfx',
        'fastapi',
        'uvicorn',
        'docker',
    ],
    extras_require={
        'dev': [
            'pytest',
            'pytest-cov',
            'flake8',
            'black',
            'mypy'
        ],
    },
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'feature-store-api=dynamic_feature_store.api:main',
        ],
    },
    include_package_data=True,
    zip_safe=False,
)