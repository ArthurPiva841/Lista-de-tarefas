<template>
  <div class="todo-list">
    <h1>📝Lista de Tarefas</h1>

    <!-- Formulário -->
    <form @submit.prevent="addTodo" class="form">
      <input
        v-model="newTodo"
        type="text"
        placeholder="Digite uma nova tarefa"
      />
      <button type="submit">Adicionar</button>
    </form>

    <!-- Lista de Tarefas -->
    <ul>
      <li v-for="todo in todos" :key="todo._id">
        <span :class="{ done: todo.done }">{{ todo.title }}</span>

        <!-- Botões de ação -->
        <button @click="toggleTodo(todo)">✔</button>
        <button @click="deleteTodo(todo._id)">🗑</button>
      </li>
    </ul>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'TodoList',
  data() {
    return {
      todos: [],
      newTodo: '',
    };
  },
  methods: {
    async fetchTodos() {
      try {
        const res = await axios.get('http://localhost:5000/todos');
        this.todos = res.data;
      } catch (err) {
        console.error('Erro ao buscar tarefas:', err);
      }
    },
    async addTodo() {
      if (!this.newTodo.trim()) return;

      try {
        await axios.post('http://localhost:5000/todos', {
          title: this.newTodo.trim(),
          done: false,
        });
        this.newTodo = '';
        this.fetchTodos();
      } catch (err) {
        console.error('Erro ao adicionar tarefa:', err);
      }
    },
    async toggleTodo(todo) {
      try {
        await axios.put(`http://localhost:5000/todos/${todo._id}`, {
          done: !todo.done,
        });
        this.fetchTodos();
      } catch (err) {
        console.error('Erro ao atualizar tarefa:', err);
      }
    },
    async deleteTodo(id) {
      try {
        await axios.delete(`http://localhost:5000/todos/${id}`);
        this.fetchTodos();
      } catch (err) {
        console.error('Erro ao excluir tarefa:', err);
      }
    },
  },
  mounted() {
    this.fetchTodos();
  },
};
</script>

<style scoped>
.todo-list {
  max-width: 500px;
  margin: 2em auto;
  padding: 1em;
  background: #f9f9f9;
  border-radius: 8px;
  box-shadow: 0 0 10px #ccc;
}

h1 {
  text-align: center;
  margin-bottom: 1em;
}

.form {
  display: flex;
  gap: 0.5em;
  margin-bottom: 1em;
}

input {
  flex: 1;
  padding: 0.5em;
}

button {
  padding: 0.5em 0.75em;
  cursor: pointer;
}

ul {
  list-style: none;
  padding: 0;
}

li {
  background: #fff;
  margin-bottom: 0.5em;
  padding: 0.75em;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-radius: 4px;
}

.done {
  text-decoration: line-through;
  color: gray;
}
</style>
