
if __name__ == "__main__":
    import CoolProp
    list_of_fluids = CoolProp.__fluids__

    list_of_fluids.sort()

    max_len = 0
    for f in list_of_fluids:
        if len(f) > max_len:
            max_len = len(f)

    fmt_vap = "CoolProp  {fluid}Vapor{pad}   EOS_CoolProp  {fluid}{pad}  Unknown  2  {fluid}{pad}  phase_gas\n"
    fmt_liq = "CoolProp  {fluid}Liquid{pad}  EOS_CoolProp  {fluid}{pad}  Unknown  2  {fluid}{pad}  phase_liquid\n"

    with open("index.eos.coolprop", "w") as f:
        for _f in list_of_fluids:
            _pad = " "*(max_len - len(_f))
            f.write(fmt_liq.format(fluid=_f, pad=_pad))
            f.write(fmt_vap.format(fluid=_f, pad=_pad))
