import { createFileRoute } from "@tanstack/react-router"

export const Route = createFileRoute("/forbidden")({
  component: Forbidden,
  head: () => ({
    meta: [
      {
        title: "Forbidden - FastAPI Template",
      },
    ],
  }),
})

function Forbidden() {
  return (
    <div className="mx-auto max-w-3xl rounded-lg border bg-white/5 p-8 text-center shadow-sm">
      <h1 className="text-3xl font-bold">Access Denied</h1>
      <p className="mt-4 text-muted-foreground">
        You do not have permission to access this page. If you believe this is
        an error, contact your administrator.
      </p>
    </div>
  )
}
