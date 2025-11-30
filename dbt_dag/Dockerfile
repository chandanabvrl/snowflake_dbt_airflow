FROM quay.io/astronomer/astro-runtime:10.3.0

# Fix dbt + click incompatibility
RUN pip install --no-cache-dir "click<8.1.7"

# Install dbt-snowflake compatible with Astro's index
RUN pip install --no-cache-dir dbt-snowflake==1.7.5

# Ensure dbt is in PATH
ENV PATH="/home/astro/.local/bin:${PATH}"
