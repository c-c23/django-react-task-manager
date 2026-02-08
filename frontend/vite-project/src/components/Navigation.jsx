import { Link } from "react-router-dom";

export function Navigation() {
  return (
    <div className="flex justify-between py-3 items-center">
      <Link to="/tasks">
        <h1 className="font-bold text-3xl mb-4">Tasks App</h1>
      </Link>
      <Link to="/tasks-create" className="bg-indigo-500 p-3 rounded-lg">Create Task</Link>
    </div>
  );
}