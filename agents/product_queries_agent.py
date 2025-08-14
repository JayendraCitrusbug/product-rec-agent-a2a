from agents import Agent, function_tool
from schemas.query_schema import ProductAgentContext
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX


@function_tool
def get_comparison_guidance(product_type: str) -> str:
    """
    Get guidance on how to compare products in a category.

    Args:
        product_type: Type of product to compare

    Returns:
        Comparison guidance
    """

    try:
        guidance = (
            f"**{product_type.title()} Comparison Guide:**\n"
            "1. **Features**: Compare key specifications\n"
            "2. **Quality**: Build materials and durability\n"
            "3. **Performance**: How well it performs its function\n"
            "4. **Price**: Value for money and budget fit\n"
            "5. **Reviews**: User feedback and expert opinions\n"
            "6. **Brand**: Reputation and customer support\n"
            "7. **Warranty**: Coverage and support options"
        )

        return guidance

    except Exception as e:

        return f"Unable to provide comparison guidance for {product_type} at this time."


@function_tool
def get_research_tips() -> str:
    """
    Get tips for researching products.

    Returns:
        Research tips and guidance
    """

    try:
        tips = (
            "**Product Research Tips:**\n\n"
            "**1. Define Your Needs**\n"
            "- List must-have vs nice-to-have features\n"
            "- Consider your use case and environment\n"
            "- Set a realistic budget range\n\n"
            "**2. Research Sources**\n"
            "- Professional reviews (TechRadar, CNET, The Verge)\n"
            "- User reviews (Amazon, Best Buy, manufacturer sites)\n"
            "- Comparison sites and spec databases\n"
            "- YouTube reviews and demonstrations\n\n"
            "**3. Key Evaluation Criteria**\n"
            "- Performance benchmarks and tests\n"
            "- Build quality and durability\n"
            "- Customer support and warranty\n"
            "- Long-term value and upgrade path\n\n"
            "**4. Shopping Tips**\n"
            "- Compare prices across multiple retailers\n"
            "- Check for sales, discounts, and bundles\n"
            "- Consider refurbished or open-box options\n"
            "- Read return policies and warranty terms"
        )
        return tips

    except Exception as e:
        return "Unable to provide research tips at this time."


@function_tool
def get_troubleshooting_guidance(product_type: str, issue_description: str) -> str:
    """
    Get troubleshooting guidance for product issues.

    Args:
        product_type: Type of product having issues
        issue_description: Description of the problem

    Returns:
        Troubleshooting guidance
    """


    try:
        guidance = (
            f"**{product_type.title()} Troubleshooting: {issue_description}**\n\n"
            "**Common Solutions:**\n"
            "1. **Basic Checks**: Restart device, check connections, update\n"
            "2. **Power Issues**: Check power source, battery, charging cables\n"
            "3. **Performance**: Clear cache, close unused apps, check storage\n"
            "4. **Connectivity**: Reset network settings, check WiFi/Bluetooth\n"
            "5. **Hardware**: Inspect for physical damage, loose connections\n\n"
            "**Step-by-Step Approach:**\n"
            "• Start with the simplest solutions first\n"
            "• Test after each step to see if issue is resolved\n"
            "• Check manufacturer's support documentation\n"
            "• Consider warranty coverage if hardware-related\n\n"
            "**When to Seek Professional Help:**\n"
            "• Physical damage or hardware failure\n"
            "• Issues persist after basic troubleshooting\n"
            "• Product still under warranty\n"
            "• Safety concerns with electrical products"
        )

        return guidance

    except Exception as e:
    
        return f"Unable to provide troubleshooting guidance for {product_type} at this time."


product_queries_agent = Agent[ProductAgentContext](
    name="ProductQueriesAgent",
    handoff_description="Handles comparison/feature/guidance/issue/fix questions",
    instructions="",
    tools=[get_comparison_guidance, get_research_tips, get_troubleshooting_guidance]
)



