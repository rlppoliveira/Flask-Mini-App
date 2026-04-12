import { useEffect, useState } from "react";
import { DataGrid } from "@mui/x-data-grid";
import Paper from "@mui/material/Paper";

export default function BookList() {
  const [rows, setRows] = useState([]);
  const [loading, setLoading] = useState(true);

  async function loadBooks() {
    try {
      const response = await fetch("http://127.0.0.1:5000/api/v1/books");
      const data = await response.json();

      const formatted = data.data.map((book) => ({
        id: book.id,
        title: book.title,
        author: book.author,
        owner: book.user?.name ?? "Unknown",
        status: book.is_borrow ? "Borrowed" : "Available",
      }));

      setRows(formatted);
    } catch (error) {
      console.error("Error loading books:", error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadBooks();
  }, []);

  const columns = [
    { field: "id", headerName: "ID", width: 70 },
    { field: "title", headerName: "Title", width: 200 },
    { field: "author", headerName: "Author", width: 150 },
    { field: "owner", headerName: "Owner", width: 150 },
    { field: "status", headerName: "Status", width: 120 },
  ];

  return (
    <Paper sx={{ height: 500, width: "100%" }}>
      <DataGrid
        rows={rows}
        columns={columns}
        loading={loading}
        pageSizeOptions={[5, 10]}
        initialState={{
          pagination: { paginationModel: { page: 0, pageSize: 5 } },
        }}
      />
    </Paper>
  );
}