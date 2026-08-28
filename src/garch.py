from arch import arch_model


def fit_garch(
    returns,
    p=1,
    q=1
):
    model = arch_model(
        returns,
        mean="Constant",
        vol="GARCH",
        p=p,
        q=q
    )

    result = model.fit(
        disp="off"
    )

    return result