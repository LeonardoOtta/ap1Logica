
codigos    = []
nomes      = []
precos     = []
estoques   = []
categorias = []
vendidos   = []


carrinho_codigos = []
carrinho_qtd     = []


historico_vendas = []
caixa = 0.0

TAXA_FIXA = 5.00
IMPOSTO   = 0.04




def pausar():
    input("\nPressione Enter para continuar...")

def indice_por_codigo(cod):
    for i in range(len(codigos)):
        if codigos[i] == cod:
            return i
    return -1

def indice_carrinho(cod):
    for i in range(len(carrinho_codigos)):
        if carrinho_codigos[i] == cod:
            return i
    return -1

def exibir_produtos(indices):
    if not indices:
        print("Nenhum produto encontrado.")
        return
    print(f"\n{'COD':>5}  {'NOME':<22} {'PRECO':>9}  {'ESTQ':>5}  {'CAT':<10}  {'VEND':>5}")
    print("-" * 60)
    for i in indices:
        print(f"{codigos[i]:>5}  {nomes[i]:<22} R${precos[i]:>8.2f}  {estoques[i]:>5}  {categorias[i]:<10}  {vendidos[i]:>5}")

def ordenar_por_preco(indices, crescente=True):
    idx = indices[:]
    n = len(idx)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            a, b = precos[idx[j]], precos[idx[j + 1]]
            if (crescente and a > b) or (not crescente and a < b):
                idx[j], idx[j + 1] = idx[j + 1], idx[j]
    return idx




def cadastrar_produto():
    print("\n-- CADASTRAR PRODUTO --")

    while True:
        try:
            cod = int(input("Codigo: "))
            if cod <= 0:
                print("Codigo deve ser positivo.")
                continue
            if indice_por_codigo(cod) != -1:
                print("Codigo ja existe.")
                continue
            break
        except ValueError:
            print("Digite um numero inteiro.")

    while True:
        nome = input("Nome: ").strip()
        if nome:
            break
        print("Nome nao pode ser vazio.")

    while True:
        try:
            preco = float(input("Preco: R$ "))
            if preco <= 0:
                print("Preco deve ser maior que zero.")
                continue
            break
        except ValueError:
            print("Digite um numero valido.")

    while True:
        try:
            estoque = int(input("Estoque inicial: "))
            if estoque < 0:
                print("Estoque nao pode ser negativo.")
                continue
            break
        except ValueError:
            print("Digite um numero inteiro.")

    while True:
        cat = input("Categoria (ex: bebida, lanche, doce): ").strip().lower()
        if cat:
            break
        print("Categoria nao pode ser vazia.")

    codigos.append(cod)
    nomes.append(nome)
    precos.append(preco)
    estoques.append(estoque)
    categorias.append(cat)
    vendidos.append(0)
    print(f"Produto '{nome}' cadastrado com sucesso!")
    pausar()




def listar_produtos():
    print("\n-- LISTAR PRODUTOS --")
    print("1. Todos")
    print("2. Por categoria")
    print("3. Com estoque > 0")
    print("4. Por faixa de preco")
    print("5. Ordenado por preco")
    opcao = input("Opcao: ").strip()

    todos = list(range(len(codigos)))

    if opcao == "1":
        exibir_produtos(todos)

    elif opcao == "2":
        cat = input("Categoria: ").strip().lower()
        filtrados = [i for i in todos if categorias[i] == cat]
        exibir_produtos(filtrados)

    elif opcao == "3":
        filtrados = [i for i in todos if estoques[i] > 0]
        exibir_produtos(filtrados)

    elif opcao == "4":
        try:
            minp = float(input("Preco minimo: R$ "))
            maxp = float(input("Preco maximo: R$ "))
            filtrados = [i for i in todos if minp <= precos[i] <= maxp]
            exibir_produtos(filtrados)
        except ValueError:
            print("Valores invalidos.")

    elif opcao == "5":
        op = input("Crescente (C) ou Decrescente (D)? ").strip().upper()
        ordenados = ordenar_por_preco(todos, crescente=(op != "D"))
        exibir_produtos(ordenados)

    else:
        print("Opcao invalida.")

    pausar()



def buscar_produto():
    print("\n-- BUSCAR PRODUTO --")
    print("1. Por codigo  2. Por nome")
    opcao = input("Opcao: ").strip()
    encontrados = []

    if opcao == "1":
        try:
            cod = int(input("Codigo: "))
            i = indice_por_codigo(cod)
            if i != -1:
                encontrados = [i]
        except ValueError:
            print("Codigo invalido.")

    elif opcao == "2":
        termo = input("Nome (parcial): ").strip().lower()
        encontrados = [i for i in range(len(nomes)) if termo in nomes[i].lower()]

    else:
        print("Opcao invalida.")

    exibir_produtos(encontrados)
    pausar()




def exibir_carrinho():
    if not carrinho_codigos:
        print("Carrinho vazio.")
        return 0.0

    print(f"\n{'COD':>5}  {'NOME':<22} {'PRECO':>9}  {'QTD':>5}  {'SUBTOTAL':>10}")
    print("-" * 60)
    total = 0.0
    for i in range(len(carrinho_codigos)):
        idx = indice_por_codigo(carrinho_codigos[i])
        subtotal = precos[idx] * carrinho_qtd[i]
        total += subtotal
        print(f"{carrinho_codigos[i]:>5}  {nomes[idx]:<22} R${precos[idx]:>8.2f}  {carrinho_qtd[i]:>5}  R${subtotal:>8.2f}")
    print("-" * 60)
    print(f"{'TOTAL PARCIAL':>48}  R${total:>8.2f}")
    return total



def adicionar_ao_carrinho():
    print("\n-- ADICIONAR AO CARRINHO --")
    try:
        cod = int(input("Codigo do produto: "))
    except ValueError:
        print("Codigo invalido.")
        pausar()
        return

    idx = indice_por_codigo(cod)
    if idx == -1:
        print("Produto nao encontrado.")
        pausar()
        return

    if estoques[idx] == 0:
        print("Produto sem estoque.")
        pausar()
        return

    print(f"{nomes[idx]} | R${precos[idx]:.2f} | Estoque: {estoques[idx]}")

    try:
        qtd = int(input("Quantidade: "))
    except ValueError:
        print("Quantidade invalida.")
        pausar()
        return

    if qtd <= 0:
        print("Quantidade deve ser maior que zero.")
        pausar()
        return

    ic = indice_carrinho(cod)
    ja_no_carrinho = carrinho_qtd[ic] if ic != -1 else 0

    if ja_no_carrinho + qtd > estoques[idx]:
        print(f"Estoque insuficiente. Disponivel: {estoques[idx] - ja_no_carrinho}")
        pausar()
        return

    if ic != -1:
        carrinho_qtd[ic] += qtd
        print(f"Quantidade atualizada para {carrinho_qtd[ic]}.")
    else:
        carrinho_codigos.append(cod)
        carrinho_qtd.append(qtd)
        print("Produto adicionado ao carrinho.")

    pausar()



def remover_do_carrinho():
    print("\n-- REMOVER DO CARRINHO --")
    if not carrinho_codigos:
        print("Carrinho vazio.")
        pausar()
        return

    exibir_carrinho()

    try:
        cod = int(input("\nCodigo do produto a remover: "))
    except ValueError:
        print("Codigo invalido.")
        pausar()
        return

    ic = indice_carrinho(cod)
    if ic == -1:
        print("Produto nao esta no carrinho.")
        pausar()
        return

    carrinho_codigos.pop(ic)
    carrinho_qtd.pop(ic)
    print("Produto removido.")
    pausar()




def checkout():
    global caixa
    print("\n-- FINALIZAR COMPRA --")

    subtotal = exibir_carrinho()
    if subtotal == 0:
        pausar()
        return

    desconto = 0.0
    taxa = TAXA_FIXA
    cupom = input("\nCupom (Enter para pular): ").strip().upper()

    if cupom == "DESC10":
        if subtotal >= 50:
            desconto = subtotal * 0.10
            print(f"Cupom DESC10 aplicado: -R${desconto:.2f}")
        else:
            print("Cupom DESC10 exige subtotal minimo de R$50,00.")
    elif cupom == "FRETEGRATIS":
        taxa = 0.0
        print("Cupom FRETEGRATIS: taxa zerada.")
    elif cupom != "":
        print("Cupom invalido.")

    imposto = subtotal * IMPOSTO
    total = subtotal - desconto + taxa + imposto

    print(f"\n  Subtotal : R${subtotal:.2f}")
    print(f"  Desconto : R${desconto:.2f}")
    print(f"  Taxa fixa: R${taxa:.2f}")
    print(f"  Imposto  : R${imposto:.2f}")
    print(f"  TOTAL    : R${total:.2f}")

    print("\n1. Dinheiro  2. Cartao")
    forma = input("Forma de pagamento: ").strip()

    if forma == "1":
        forma_str = "Dinheiro"
        while True:
            try:
                pago = float(input("Valor pago: R$ "))
                if pago < total:
                    print(f"Valor insuficiente. Total: R${total:.2f}")
                else:
                    print(f"Troco: R${pago - total:.2f}")
                    break
            except ValueError:
                print("Valor invalido.")
    elif forma == "2":
        forma_str = "Cartao"
    else:
        print("Forma de pagamento invalida. Compra cancelada.")
        pausar()
        return

    confirmar = input("\nConfirmar compra? (S/N): ").strip().upper()
    if confirmar != "S":
        print("Compra cancelada.")
        pausar()
        return

    resumo_itens = ""
    qtd_total = 0
    for i in range(len(carrinho_codigos)):
        idx = indice_por_codigo(carrinho_codigos[i])
        estoques[idx] -= carrinho_qtd[i]
        vendidos[idx] += carrinho_qtd[i]
        qtd_total += carrinho_qtd[i]
        resumo_itens += f"{nomes[idx]} x{carrinho_qtd[i]}, "

    caixa += total
    registro = (
        f"Total: R${total:.2f} | Itens: {qtd_total} | "
        f"Pagamento: {forma_str} | Produtos: {resumo_itens.rstrip(', ')}"
    )
    historico_vendas.append(registro)
    carrinho_codigos.clear()
    carrinho_qtd.clear()

    print("Compra finalizada com sucesso!")
    pausar()




def repor_estoque():
    print("\n-- REPOR ESTOQUE --")
    try:
        cod = int(input("Codigo do produto: "))
    except ValueError:
        print("Codigo invalido.")
        pausar()
        return

    idx = indice_por_codigo(cod)
    if idx == -1:
        print("Produto nao encontrado.")
        pausar()
        return

    print(f"{nomes[idx]} | Estoque atual: {estoques[idx]}")
    try:
        qtd = int(input("Quantidade a adicionar: "))
        if qtd <= 0:
            print("Quantidade deve ser positiva.")
            pausar()
            return
    except ValueError:
        print("Quantidade invalida.")
        pausar()
        return

    estoques[idx] += qtd
    print(f"Estoque atualizado para {estoques[idx]}.")
    pausar()




def relatorios():
    print("\n-- RELATORIOS --")
    if not codigos:
        print("Nenhum produto cadastrado.")
        pausar()
        return

    print(f"Faturamento total: R${caixa:.2f}")

    idx_max = 0
    for i in range(1, len(vendidos)):
        if vendidos[i] > vendidos[idx_max]:
            idx_max = i
    print(f"Produto mais vendido: {nomes[idx_max]} ({vendidos[idx_max]} unidades)")

    idx_min = 0
    for i in range(1, len(estoques)):
        if estoques[i] < estoques[idx_min]:
            idx_min = i
    print(f"Menor estoque: {nomes[idx_min]} ({estoques[idx_min]} unidades)")

    cats_unicas = []
    for c in categorias:
        if c not in cats_unicas:
            cats_unicas.append(c)

    cat_vendas = []
    for c in cats_unicas:
        total_cat = 0
        for i in range(len(categorias)):
            if categorias[i] == c:
                total_cat += vendidos[i]
        cat_vendas.append(total_cat)

    idx_cat = 0
    for i in range(1, len(cat_vendas)):
        if cat_vendas[i] > cat_vendas[idx_cat]:
            idx_cat = i
    print(f"Categoria mais vendida: {cats_unicas[idx_cat]} ({cat_vendas[idx_cat]} unidades)")

    if historico_vendas:
        soma = 0.0
        for v in historico_vendas:
            try:
                soma += float(v.split("|")[0].split("R$")[1].strip())
            except Exception:
                pass
        print(f"Ticket medio: R${soma / len(historico_vendas):.2f} ({len(historico_vendas)} vendas)")
    else:
        print("Ticket medio: sem vendas registradas.")

    pausar()




def historico():
    print("\n-- HISTORICO DE VENDAS --")
    if not historico_vendas:
        print("Nenhuma venda registrada.")
        pausar()
        return

    try:
        n = int(input(f"Quantas vendas exibir? (total: {len(historico_vendas)}): "))
        n = max(1, min(n, len(historico_vendas)))
    except ValueError:
        n = len(historico_vendas)

    inicio = len(historico_vendas) - n
    for i in range(inicio, len(historico_vendas)):
        print(f"  #{i + 1}  {historico_vendas[i]}")

    pausar()




def menu_principal():
    while True:
        print("\n" + "=" * 40)
        print("         SISTEMA DE LOJA")
        print("=" * 40)
        print("1. Cadastrar produto")
        print("2. Listar produtos")
        print("3. Buscar produto")
        print("4. Carrinho: adicionar item")
        print("5. Carrinho: remover item")
        print("6. Finalizar compra")
        print("7. Repor estoque")
        print("8. Relatorios")
        print("9. Historico de vendas")
        print("0. Sair")
        print(f"Caixa: R${caixa:.2f}  |  Carrinho: {len(carrinho_codigos)} item(s)")
        print("=" * 40)

        opcao = input("Opcao: ").strip()

        if   opcao == "1": 
            cadastrar_produto()
        elif opcao == "2": 
            listar_produtos()
        elif opcao == "3": 
            buscar_produto()
        elif opcao == "4": 
            adicionar_ao_carrinho()
        elif opcao == "5": 
            remover_do_carrinho()
        elif opcao == "6": 
            checkout()
        elif opcao == "7": 
            repor_estoque()
        elif opcao == "8": 
            relatorios()
        elif opcao == "9": 
            historico()
        elif opcao == "0":
            print("Ate logo!")
            break
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    menu_principal()