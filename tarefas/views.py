from django.shortcuts import render

def listar_tarefas(request):
    tarefas = Tarefa.objects.all()
    dados = []
    for t in tarefas:
        dados.append({
            "id": t.id,
            "titulo": t.titulo,
            "responsavel": t.usuario_responsavel.nome if t.usuario_responsavel else "Não atribuída"
        })
    return JsonResponse(dados, safe=False)