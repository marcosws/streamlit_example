# Aplicativo de Exemplo Streamlit

Este é um projeto de demonstração que mostra várias funcionalidades do framework Streamlit para criação de aplicações web com Python.

## 📋 Requisitos

- Python 3.12+
- Ambiente virtual Python (venv)
- Dependências listadas em `requirements.txt`:
  - streamlit==1.31.0
  - pandas==2.2.0
  - numpy==1.26.3

## 🚀 Instalação

1. Clone o repositório ou baixe os arquivos do projeto

2. Crie e ative um ambiente virtual Python:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/MacOS
# ou
.venv\Scripts\activate     # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 💻 Executando o Aplicativo

Para iniciar o aplicativo, execute:
```bash
streamlit run app.py
```

O aplicativo estará disponível em:
- URL Local: http://localhost:8501
- URL da Rede: http://seu-ip:8501

## 🛠 Funcionalidades

O aplicativo demonstra as seguintes funcionalidades do Streamlit:

### Interface Principal
- Título e cabeçalho personalizados
- Texto informativo de boas-vindas

### Barra Lateral (Sidebar)
- Campo de entrada de texto para nome
- Slider para seleção de idade

### Visualização de Dados
- Gráfico de linha interativo com dados aleatórios
- Tabela de dados usando pandas DataFrame
- Exibição dinâmica dos dados inseridos pelo usuário

### Elementos Interativos
- Botão para gerar números aleatórios
- Caixa de seleção (selectbox) com múltiplas opções
- Checkbox para mostrar/ocultar informações adicionais

## 📁 Estrutura do Projeto

```
streamlit_example/
├── .venv/                 # Ambiente virtual Python
├── app.py                 # Arquivo principal do aplicativo
├── requirements.txt       # Dependências do projeto
└── README.md             # Documentação
```

## 📝 Descrição dos Arquivos

### app.py
Contém o código principal do aplicativo, incluindo:
- Configuração da interface do usuário
- Geração de dados de exemplo
- Criação de gráficos e tabelas
- Implementação de widgets interativos

### requirements.txt
Lista todas as dependências Python necessárias com suas versões específicas para garantir a compatibilidade.

## 🔧 Personalização

O aplicativo pode ser personalizado de várias formas:

1. **Dados**: Modifique o DataFrame para usar seus próprios dados
2. **Estilo**: Utilize os métodos do Streamlit para personalizar cores e layout
3. **Widgets**: Adicione ou modifique os elementos interativos
4. **Visualizações**: Implemente diferentes tipos de gráficos e visualizações

## 🤝 Contribuição

Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Enviar pull requests

## 📚 Recursos Adicionais

- [Documentação oficial do Streamlit](https://docs.streamlit.io/)
- [Galeria de exemplos do Streamlit](https://streamlit.io/gallery)
- [Componentes do Streamlit](https://streamlit.io/components)

## 🔄 Atualizações e Manutenção

Para manter o projeto atualizado:
1. Verifique regularmente as atualizações das dependências
2. Teste o aplicativo após as atualizações
3. Mantenha a documentação sincronizada com as mudanças

## ❗ Solução de Problemas

### Problemas Comuns:

1. **Erro ao iniciar o servidor**:
   - Verifique se o ambiente virtual está ativo
   - Confirme se todas as dependências estão instaladas

2. **Problemas de renderização**:
   - Limpe o cache do navegador
   - Reinicie o servidor Streamlit

3. **Conflitos de porta**:
   - Verifique se a porta 8501 está disponível
   - Use `streamlit run app.py --port [número]` para uma porta diferente
