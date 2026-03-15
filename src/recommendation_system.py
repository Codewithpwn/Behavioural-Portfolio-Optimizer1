def recommend_action(risk, bias):

    if bias == "Investor shows Overconfidence Bias":
        return "Reduce risky assets and diversify portfolio"

    if risk > 0.05:
        return "Portfolio risk is high. Consider safer assets"

    return "Portfolio looks balanced"