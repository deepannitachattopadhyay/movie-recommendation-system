import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav style={{ padding: "15px", borderBottom: "1px solid gray" }}>
      <Link to="/" style={{ marginRight: "15px" }}>Home</Link>
      <Link to="/search" style={{ marginRight: "15px" }}>Search</Link>
      <Link to="/recommendations">Recommendations</Link>
    </nav>
  );
}
